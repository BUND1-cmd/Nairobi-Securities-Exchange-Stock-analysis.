import pandas as pd


UNIVERSE = ['ABSA', 'COOP', 'DTK', 'EQTY', 'HFCK', 'IMH', 'KCB', 'NCBA', 'SBIC', 'SCBK']


NPL_BY_YEAR = {2019: 9.75, 2020: 11.88, 2021: 10.89, 2022: 10.75, 2023: 12.34, 2024: 13.57}
VOL_WINDOW = 20


def daily_returns(clean):
    df = clean[clean['code'].isin(UNIVERSE) & ~clean['no_trade']].copy()
    df = df.sort_values(['code', 'date'])
    df['ret'] = df.groupby('code')['day_price'].pct_change()
    return df


def npl_labels():
    labels = {}
    for year in range(2020, 2025):
        labels[year] = 'rising' if NPL_BY_YEAR[year] > NPL_BY_YEAR[year - 1] else 'falling'
    return labels


def add_features(rets):
    df = rets[~rets['spike_flag']].copy()
    df['vol_20'] = (df.groupby('code')['ret']
                      .rolling(VOL_WINDOW).std()
                      .reset_index(level=0, drop=True))
    df['npl_label'] = df['date'].dt.year.map(npl_labels())
    df['market_ret'] = df['date'].map(df.groupby('date')['ret'].mean())
    return df


def primary_table(df):
    per_bank = df.groupby(['code', 'npl_label']).agg(
        avg_ret=('ret', 'mean'),
        avg_vol=('vol_20', 'mean'),
        days=('ret', 'count'),
    )
    bank_avg = df.groupby('npl_label').agg(
        avg_ret=('ret', 'mean'),
        avg_vol=('vol_20', 'mean'),
        days=('ret', 'count'),
    )
    return per_bank, bank_avg


if __name__ == '__main__':
    clean = pd.read_csv('data/clean/banks_2020_2024.csv', parse_dates=['date'])
    rets = daily_returns(clean)
    df = add_features(rets)

    print('NPL labels:', npl_labels())

   
    imh = df[(df['code'] == 'IMH') & (df['date'].between('2021-05-03', '2021-05-12'))]
    print(imh[['date', 'ret', 'vol_20', 'npl_label']])

   
    per_bank, bank_avg = primary_table(df)
    print(per_bank.round(4))
    print(bank_avg.round(4))

    df_no2020 = df[df['date'].dt.year != 2020]
    per_bank_no2020, bank_avg_no2020 = primary_table(df_no2020)
    print('--- Test 1: excluding 2020 ---')
    print(bank_avg_no2020.round(4))
    print(per_bank_no2020.round(4))
    for window in [10, 40]:
       tmp = df.copy()
       tmp['vol_20'] = (tmp.groupby('code')['ret']
                        .rolling(window).std()
                        .reset_index(level=0, drop=True))
       _, bank_avg_w = primary_table(tmp)
       print(f'--- Test 2: {window}-day window ---')
       print(bank_avg_w.round(4))
    # Robustness test 3: include the IMH spike rows
    tmp = rets.copy()
    tmp['vol_20'] = tmp.groupby('code')['ret'].rolling(20).std().reset_index(level=0, drop=True)
    tmp['npl_label'] = tmp['date'].dt.year.map(npl_labels())
    per_bank_spike, bank_avg_spike = primary_table(tmp)
    print('--- Test 3: spike rows included ---')
    print(bank_avg_spike.round(4))
    print(per_bank_spike.round(4))