import glob
import os
import pandas as pd

RAW_DIR = 'data/raw'

RENAME = {
    'DATE': 'date', 'Date': 'date',
    'CODE': 'code', 'Code': 'code',
    'NAME': 'name', 'Name': 'name',
    '12m Low': 'low_12m', '12m High': 'high_12m',
    'Day Low': 'day_low', 'Day High': 'day_high',
    'Day Price': 'day_price', 'Previous': 'previous',
    'Change': 'change', 'Change%': 'change_pct',
    'Volume': 'volume',
    'Adjust': 'adjust', 'Adjusted Price': 'adjust',
}


def load_year(path):
    df = pd.read_csv(path, encoding='utf-8-sig', dtype=str)
    df = df.rename(columns=RENAME)
    df['date'] = pd.to_datetime(df['date'], format='%d-%b-%y')
    df['source_file'] = os.path.basename(path)
    return df


def load_all():
    files = sorted(glob.glob(os.path.join(RAW_DIR, 'NSE_*.csv')))
    return pd.concat([load_year(f) for f in files], ignore_index=True)


NUMERIC = ['low_12m', 'high_12m', 'day_low', 'day_high', 'day_price', 'previous', 'change', 'volume']


def to_number(series):
    cleaned = series.str.replace(',', '', regex=False).str.strip()
    return pd.to_numeric(cleaned.replace('-', None), errors='coerce')


def fix_numbers(df):
    df = df.copy()
    for col in NUMERIC:
        df[col] = to_number(df[col])
    df['change_pct'] = pd.to_numeric(df['change_pct'].str.replace('%', '', regex=False), errors='coerce')
    df = df.drop(columns=['adjust'])
    return df

BONUS_DATE = pd.Timestamp('2021-05-11')

def adjust_and_flag(df):
    df = df.copy()
    df['no_trade'] = df['volume'].isna()
    imh = df['code'] == 'IMH'
    recalc = imh & df['change'].notna()
    before = imh & (df['date'] < BONUS_DATE)
    price_cols = ['low_12m', 'high_12m', 'day_low', 'day_high', 'day_price']
    df.loc[before, price_cols] = df.loc[before, price_cols] / 2
    df.loc[before, 'volume'] = df.loc[before, 'volume'] * 2
    prev_adj = imh & (df['date'] <= BONUS_DATE)
    df.loc[prev_adj, 'previous'] = df.loc[prev_adj, 'previous'] / 2
    df.loc[recalc, 'change'] = df.loc[recalc, 'day_price'] - df.loc[recalc, 'previous']
    df.loc[recalc, 'change_pct'] = df.loc[recalc, 'change'] / df.loc[recalc, 'previous'] * 100
    df['bonus_adjusted'] = prev_adj
    df['spike_flag'] = imh & df['date'].between('2024-08-21', '2024-08-30')
    return df
banks = ['ABSA','COOP','DTK','EQTY','HFCK','IMH','KCB','NBK','NCBA','SBIC','SCBK']

if __name__ == '__main__':
    raw = load_all()
    clean = adjust_and_flag(fix_numbers(raw))
    imh = clean[clean['code'] == 'IMH']
    window = imh[(imh['date'] >= '2021-05-03') & (imh['date'] <= '2021-05-12')]
    print(window[['date', 'day_price', 'previous', 'change', 'change_pct', 'volume', 'bonus_adjusted']])
    print('no-trade rows:', clean['no_trade'].sum())
    print('bonus-adjusted rows:', clean['bonus_adjusted'].sum())
    print('spike rows flagged:', clean['spike_flag'].sum())
    print(clean[clean['code'].isin(banks)].groupby('code')['no_trade'].sum())
    clean[clean['code'].isin(banks)].to_csv('data/clean/banks_2020_2024.csv', index=False)