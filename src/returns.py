import pandas as pd


UNIVERSE = ['ABSA', 'COOP', 'DTK', 'EQTY', 'HFCK', 'IMH', 'KCB', 'NCBA', 'SBIC', 'SCBK']


def daily_returns(clean):
    df = clean[clean['code'].isin(UNIVERSE) & ~clean['no_trade']].copy()
    df = df.sort_values(['code', 'date'])
    df['ret'] = df.groupby('code')['day_price'].pct_change()
    return df[['date', 'code', 'day_price', 'ret', 'spike_flag', 'bonus_adjusted']]
   


if __name__ == '__main__':
    clean = pd.read_csv('data/clean/banks_2020_2024.csv', parse_dates=['date'])
    rets = daily_returns(clean)
    clean_rets = rets[~rets['spike_flag']]
    market = clean_rets.groupby('date')['ret'].mean()
    print(market.head())

    print(rets.groupby('code').size())
    rets['vol_20'] = rets.groupby('code')['ret'].rolling(20).std().reset_index(level=0, drop=True)

    imh = rets[rets['code'] == 'IMH']
    print(imh[['date', 'ret', 'vol_20']].tail(5))
    print(imh[(imh['date'] >= '2024-08-19') & (imh['date'] <= '2024-09-20')][['date', 'ret', 'vol_20']])


    imh = rets[rets['code'] == 'IMH']
    print(imh[(imh['date'] >= '2021-05-03') & (imh['date'] <= '2021-05-12')])
    clean_rets = rets[~rets['spike_flag']].copy()
    clean_rets['vol_20'] = clean_rets.groupby('code')['ret'].rolling(20).std().reset_index(level=0, drop=True)

    imh_clean = clean_rets[clean_rets['code'] == 'IMH']
    print(imh_clean[(imh_clean['date'] >= '2024-08-19') & (imh_clean['date'] <= '2024-09-20')][['date', 'ret', 'vol_20']])