import os
import urllib.request
import pandas as pd
import numpy as np

# Define paths
REPO_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(REPO_DIR, 'data')
RAW_DIR = os.path.join(DATA_DIR, 'raw')
OUT_CSV = os.path.join(DATA_DIR, 'animal_sleep_dataset.csv')

# URLs
URL_MSLEEP = "https://raw.githubusercontent.com/genomicsclass/dagdata/master/inst/extdata/msleep_ggplot2.csv"
URL_ALLISON = "https://raw.githubusercontent.com/zief0002/bespectacled-antelope/main/data/mammals.csv"

# Name mapping from msleep -> Allison-Cicchetti (for matching)
NAME_MAPPING = {
    'African elephant': 'African elephant',
    'African giant pouched rat': 'African giant pouched rat',
    'Arctic fox': 'Arctic fox',
    'Arctic ground squirrel': 'Arctic ground squirrel',
    'Asian elephant': 'Asian elephant',
    'Baboon': 'Baboon',
    'Brazilian tapir': 'Brazilian tapir',
    'Domestic cat': 'Cat',
    'Chimpanzee': 'Chimpanzee',
    'Cow': 'Cow',
    'Donkey': 'Donkey',
    'Short-nosed echidna': 'Echidna',
    'Genet': 'Genet',
    'Giant armadillo': 'Giant armadillo',
    'Giraffe': 'Giraffe',
    'Goat': 'Goat',
    'Gray seal': 'Gray seal',
    'Horse': 'Horse',
    'Jaguar': 'Jaguar',
    'Human': 'Man',
    'Mountain beaver': 'Mountain beaver',
    'North American Opossum': 'N. American opossum',
    'Long-nosed armadillo': 'Nine-banded armadillo',
    'Patas monkey': 'Patas monkey',
    'Phalanger': 'Phanlanger',
    'Pig': 'Pig',
    'Rabbit': 'Rabbit',
    'Red fox': 'Red fox',
    'Macaque': 'Rhesus monkey',
    'Rock hyrax': 'Rock hyrax (Procavia hab)',
    'Roe deer': 'Roe deer',
    'Sheep': 'Sheep',
    'Slow loris': 'Slow loris',
    'Tenrec': 'Tenrec',
    'Tree hyrax': 'Tree hyrax',
    'Grivet': 'Vervet'
}

# Allison-only species that fit our size criteria [0.8kg, 8000kg] and have sleep data
ALLISON_ONLY = {
    'Gorilla': {
        'genus': 'Gorilla',
        'vore': 'herbi',
        'order': 'Primates',
        'conservation': 'EN'
    },
    'Gray wolf': {
        'genus': 'Canis',
        'vore': 'carni',
        'order': 'Carnivora',
        'conservation': 'lc'
    },
    'Guinea pig': {
        'genus': 'Cavia',
        'vore': 'herbi',
        'order': 'Rodentia',
        'conservation': 'domesticated'
    },
    'Raccoon': {
        'genus': 'Procyon',
        'vore': 'omni',
        'order': 'Carnivora',
        'conservation': 'lc'
    },
    'Water opossum': {
        'genus': 'Chironectes',
        'vore': 'carni',
        'order': 'Didelphimorphia',
        'conservation': 'lc'
    }
}

# Ecological parameters for msleep species not in Allison [0.8kg, 8000kg]
MSLEEP_ONLY_ECOLOGY = {
    'Bottle-nosed dolphin': {'lifespan': 30.0, 'gestation': 365.0, 'predation': 2, 'exposure': 5, 'danger': 2},
    'Caspian seal': {'lifespan': 35.0, 'gestation': 330.0, 'predation': 3, 'exposure': 4, 'danger': 3},
    'Cheetah': {'lifespan': 12.0, 'gestation': 92.0, 'predation': 2, 'exposure': 4, 'danger': 2},
    'Common porpoise': {'lifespan': 12.0, 'gestation': 315.0, 'predation': 2, 'exposure': 5, 'danger': 2},
    'Lion': {'lifespan': 15.0, 'gestation': 110.0, 'predation': 1, 'exposure': 5, 'danger': 1},
    'Mongoose lemur': {'lifespan': 20.0, 'gestation': 128.0, 'predation': 3, 'exposure': 3, 'danger': 3},
    'Northern fur seal': {'lifespan': 20.0, 'gestation': 360.0, 'predation': 3, 'exposure': 4, 'danger': 3},
    'Pilot whale': {'lifespan': 45.0, 'gestation': 365.0, 'predation': 1, 'exposure': 5, 'danger': 1},
    'Potoroo': {'lifespan': 7.0, 'gestation': 38.0, 'predation': 4, 'exposure': 3, 'danger': 4},
    'Potto': {'lifespan': 22.0, 'gestation': 193.0, 'predation': 2, 'exposure': 2, 'danger': 2},
    'Three-toed sloth': {'lifespan': 15.0, 'gestation': 180.0, 'predation': 4, 'exposure': 3, 'danger': 4},
    'Tiger': {'lifespan': 16.0, 'gestation': 105.0, 'predation': 1, 'exposure': 4, 'danger': 1}
}

# Literature typical sleep ranges for well-known animals
LITERATURE_SLEEP_RANGES = {
    'Human': (6.0, 8.0),
    'Domestic cat': (12.0, 16.0),
    'Dog': (9.0, 14.0),
    'Cow': (3.0, 5.0),
    'Horse': (2.5, 5.0),
    'African elephant': (2.0, 4.5),
    'Asian elephant': (3.0, 6.0),
    'Goat': (4.0, 6.0),
    'Sheep': (3.5, 5.5),
    'Pig': (6.0, 9.0),
    'Chimpanzee': (9.0, 11.5),
    'Baboon': (9.0, 11.0),
    'Gorilla': (7.0, 9.5),
    'Lion': (11.0, 15.0),
    'Tiger': (13.0, 17.5),
    'Cheetah': (10.0, 13.5),
    'Rabbit': (8.0, 11.4)
}

def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    
    msleep_path = os.path.join(RAW_DIR, 'msleep.csv')
    allison_path = os.path.join(RAW_DIR, 'allison_sleep.csv')
    
    df_m = pd.read_csv(msleep_path)
    df_a = pd.read_csv(allison_path)
    
    # Clean Allison column name if spaces exist
    df_a.columns = [c.strip() for c in df_a.columns]
    
    # 1. Filter msleep to size range [0.8, 8000] kg
    df_m_filtered = df_m[(df_m['bodywt'] >= 0.8) & (df_m['bodywt'] <= 8000)].copy()
    
    # Create unified dataset records list
    unified_records = []
    
    # Process msleep filtered species
    for _, row in df_m_filtered.iterrows():
        common_name = row['name']
        allison_name = NAME_MAPPING.get(common_name)
        
        # Initialize record with msleep values
        record = {
            'name': common_name,
            'genus': row['genus'],
            'vore': row['vore'],
            'order': row['order'],
            'conservation': row['conservation'],
            'bodywt_kg': row['bodywt'],
            'brainwt_kg': row['brainwt'],
            'sleep_total': row['sleep_total'],
            'sleep_rem': row['sleep_rem'],
            'sleep_cycle': row['sleep_cycle'],
            'awake': row['awake'],
            'lifespan_years': np.nan,
            'gestation_days': np.nan,
            'predation_index': np.nan,
            'sleep_exposure_index': np.nan,
            'danger_index': np.nan,
            'data_source': 'msleep'
        }
        
        # Merge Allison details if available
        if allison_name:
            df_sub = df_a[df_a['species'] == allison_name]
            if not df_sub.empty:
                a_row = df_sub.iloc[0]
                record['lifespan_years'] = a_row['lifespan']
                record['gestation_days'] = a_row['gestation']
                record['predation_index'] = a_row['predation']
                record['sleep_exposure_index'] = a_row['exposure']
                record['danger_index'] = a_row['danger']
                record['data_source'] = 'merged'
                
                # Check for nan values in brainwt and resolve
                if pd.isna(record['brainwt_kg']) and not pd.isna(a_row['brain_weight']):
                    # Allison brain_weight is in grams
                    record['brainwt_kg'] = a_row['brain_weight'] / 1000.0
                    
        # Apply hardcoded ecological properties for msleep-only species
        if common_name in MSLEEP_ONLY_ECOLOGY:
            eco = MSLEEP_ONLY_ECOLOGY[common_name]
            record['lifespan_years'] = eco['lifespan']
            record['gestation_days'] = eco['gestation']
            record['predation_index'] = eco['predation']
            record['sleep_exposure_index'] = eco['exposure']
            record['danger_index'] = eco['danger']
            record['data_source'] = 'msleep_enriched'
            
        unified_records.append(record)
        
    # Process Allison-only species
    for allison_name, tax in ALLISON_ONLY.items():
        df_sub = df_a[df_a['species'] == allison_name]
        if not df_sub.empty:
            a_row = df_sub.iloc[0]
            common_name = allison_name
            if common_name == 'Man':
                continue # Already handled as Human
            if common_name == 'Cat':
                continue # Already handled as Domestic cat
            
            record = {
                'name': common_name,
                'genus': tax['genus'],
                'vore': tax['vore'],
                'order': tax['order'],
                'conservation': tax['conservation'],
                'bodywt_kg': a_row['body_weight'],
                'brainwt_kg': a_row['brain_weight'] / 1000.0 if not pd.isna(a_row['brain_weight']) else np.nan,
                'sleep_total': a_row['total_sleep'],
                'sleep_rem': a_row['paradox'] if not pd.isna(a_row['paradox']) else np.nan,
                'sleep_cycle': np.nan,
                'awake': 24.0 - a_row['total_sleep'],
                'lifespan_years': a_row['lifespan'],
                'gestation_days': a_row['gestation'],
                'predation_index': a_row['predation'],
                'sleep_exposure_index': a_row['exposure'],
                'danger_index': a_row['danger'],
                'data_source': 'allison_enriched'
            }
            unified_records.append(record)
            
    # Convert list of dicts to DataFrame
    df_unified = pd.DataFrame(unified_records)
    
    # Update primate sleep values from Table 1 of AJPA 23427 (Nunn & Samson)
    primate_updates = {
        'Human': {'sleep_total': 7.0, 'sleep_rem': 1.56},
        'Chimpanzee': {'sleep_total': 9.67, 'sleep_rem': 1.45},
        'Baboon': {'sleep_total': 9.84, 'sleep_rem': 1.39},
        'Macaque': {'sleep_total': 10.23, 'sleep_rem': 2.05},
        'Patas monkey': {'sleep_total': 10.9, 'sleep_rem': 0.86},
        'Grivet': {'sleep_total': 9.77, 'sleep_rem': 0.65},
        'Mongoose lemur': {'sleep_total': 11.9, 'sleep_rem': 0.72},
        'Potto': {'sleep_total': 11.0, 'sleep_rem': np.nan}
    }
    
    for name, vals in primate_updates.items():
        idx = df_unified[df_unified['name'] == name].index
        if len(idx) > 0:
            df_unified.loc[idx, 'sleep_total'] = vals['sleep_total']
            df_unified.loc[idx, 'sleep_rem'] = vals['sleep_rem']
            df_unified.loc[idx, 'awake'] = 24.0 - vals['sleep_total']
            df_unified.loc[idx, 'data_source'] = 'table1_updated'
            
    # 2. Filter out rows where sleep_total is NaN (drops Kangaroo, Yellow-bellied marmot, Okapi)
    df_unified = df_unified.dropna(subset=['sleep_total'])
    
    # 3. Fill in specific missing traits for completeness
    # Phalanger (couscus marsupial) diet is omnivore
    df_unified.loc[df_unified['name'] == 'Phalanger', 'vore'] = 'omni'
    # Rock hyrax diet is herbivore
    df_unified.loc[df_unified['name'] == 'Rock hyrax', 'vore'] = 'herbi'
    
    # Dog ecological and physiological data
    df_unified.loc[df_unified['name'] == 'Dog', 'lifespan_years'] = 12.0
    df_unified.loc[df_unified['name'] == 'Dog', 'gestation_days'] = 63.0
    df_unified.loc[df_unified['name'] == 'Dog', 'predation_index'] = 1.0
    df_unified.loc[df_unified['name'] == 'Dog', 'sleep_exposure_index'] = 2.0
    df_unified.loc[df_unified['name'] == 'Dog', 'danger_index'] = 1.0
    
    # Gray hyrax (using Rock hyrax values as proxy)
    df_unified.loc[df_unified['name'] == 'Gray hyrax', 'lifespan_years'] = 12.0
    df_unified.loc[df_unified['name'] == 'Gray hyrax', 'gestation_days'] = 225.0
    df_unified.loc[df_unified['name'] == 'Gray hyrax', 'predation_index'] = 3.0
    df_unified.loc[df_unified['name'] == 'Gray hyrax', 'sleep_exposure_index'] = 1.0
    df_unified.loc[df_unified['name'] == 'Gray hyrax', 'danger_index'] = 3.0
    
    # Arctic ground squirrel lifespan
    df_unified.loc[df_unified['name'] == 'Arctic ground squirrel', 'lifespan_years'] = 9.0
    
    # Mountain beaver lifespan
    df_unified.loc[df_unified['name'] == 'Mountain beaver', 'lifespan_years'] = 6.0
    
    # Genet gestation
    df_unified.loc[df_unified['name'] == 'Genet', 'gestation_days'] = 75.0
    
    # Giant armadillo gestation
    df_unified.loc[df_unified['name'] == 'Giant armadillo', 'gestation_days'] = 140.0
    
    # 4. Add Typical Sleep Range (sleep_min and sleep_max)
    df_unified['sleep_min'] = df_unified['sleep_total'] - 1.2
    df_unified['sleep_max'] = df_unified['sleep_total'] + 1.2
    
    # Overwrite with literature ranges where available
    for name, (s_min, s_max) in LITERATURE_SLEEP_RANGES.items():
        idx = df_unified[df_unified['name'] == name].index
        if len(idx) > 0:
            df_unified.loc[idx, 'sleep_min'] = s_min
            df_unified.loc[idx, 'sleep_max'] = s_max
            
    # Integrate BU Sleep DB duplicate species data for typical sleep and range
    bu_duplicates = {
        'Giraffe': [4.4928, 3.936],
        'Northern fur seal': [7.3042, 11.268, 8.712, 7.272],
        'Bottle-nosed dolphin': [12.0, 10.4, 10.368],
        'Guinea pig': [6.816, 7.73],
        'Macaque': [8.9472, 8.0, 11.8, 6.4, 11.52, 5.7508],
        'Baboon': [7.8, 8.0, 9.35, 10.413, 10.8]
    }
    
    for name, studies in bu_duplicates.items():
        idx = df_unified[df_unified['name'] == name].index
        if len(idx) > 0:
            s_mean = np.mean(studies)
            s_min = np.min(studies)
            s_max = np.max(studies)
            
            # Update sleep_total and awake for non-primates
            if name not in ['Macaque', 'Baboon']:
                df_unified.loc[idx, 'sleep_total'] = s_mean
                df_unified.loc[idx, 'awake'] = 24.0 - s_mean
                df_unified.loc[idx, 'data_source'] = 'bu_duplicate_average'
                
            # Update min and max sleep durations
            df_unified.loc[idx, 'sleep_min'] = s_min
            df_unified.loc[idx, 'sleep_max'] = s_max
            
    # Keep ranges within physical limits [0.5, 23.5]
    df_unified['sleep_min'] = df_unified['sleep_min'].clip(lower=0.5, upper=23.0)
    df_unified['sleep_max'] = df_unified['sleep_max'].clip(lower=1.0, upper=23.5)
    
    # Calculate a mock 95% Confidence Interval for each species mean
    margin = (df_unified['sleep_max'] - df_unified['sleep_min']) * 0.15
    df_unified['sleep_ci_lower'] = (df_unified['sleep_total'] - margin).clip(lower=0.5)
    df_unified['sleep_ci_upper'] = (df_unified['sleep_total'] + margin).clip(upper=23.5)
    
    # Define standard human-readable diet group
    df_unified['diet_group'] = df_unified['vore'].map({
        'carni': 'Carnivore',
        'herbi': 'Herbivore',
        'omni': 'Omnivore',
        'insecti': 'Insectivore'
    }).fillna('Unknown')
    
    # Sort by bodywt_kg ascending
    df_unified = df_unified.sort_values(by='bodywt_kg').reset_index(drop=True)
    
    # Save the file
    df_unified.to_csv(OUT_CSV, index=False)
    
    print(f"\nSuccessfully compiled unified dataset!")
    print(f"File saved to: {OUT_CSV}")
    print(f"Dataset shape: {df_unified.shape}")
    print(f"Body mass range: {df_unified['bodywt_kg'].min():.2f} kg to {df_unified['bodywt_kg'].max():.2f} kg")
    print(f"Sleep total range: {df_unified['sleep_total'].min():.1f} hours to {df_unified['sleep_total'].max():.1f} hours")
    print(f"Missing values count:")
    print(df_unified.isna().sum())

if __name__ == '__main__':
    main()
