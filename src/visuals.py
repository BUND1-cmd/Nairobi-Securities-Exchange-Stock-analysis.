import os
import matplotlib.pyplot as plt
import pandas as pd
from returns import daily_returns, primary_table, npl_labels

CLEAN = 'data/clean/banks_2020_2024.csv'
OUT = 'charts/stage6_volatility_dashboard.png'


def volatility_table(rets, window=20, drop_spikes=True, drop_year=None):
    df = rets[~rets['spike_flag']].copy() if drop_spikes else rets.copy()
    df['vol_20'] = df.groupby('code')['ret'].rolling(window).std().reset_index(level=0, drop=True)
    if drop_year is not None:
        df = df[df['date'].dt.year != drop_year]
    df['npl_label'] = df['date'].dt.year.map(npl_labels())
    return primary_table(df)


def gap(bank_avg):
    return bank_avg.loc['rising', 'avg_vol'] - bank_avg.loc['falling', 'avg_vol']


if __name__ == '__main__':
    clean = pd.read_csv(CLEAN, parse_dates=['date'])
    rets = daily_returns(clean)

    per_bank, bank_avg = volatility_table(rets)
    vol = per_bank['avg_vol'].unstack('npl_label')
    bank_gap = (vol['rising'] - vol['falling']).sort_values()
    primary_gap = gap(bank_avg)
    n_higher = int((bank_gap > 0).sum())
    n_banks = len(bank_gap)

    
    tests = {
        'Primary (20-day, spikes excluded)': primary_gap,
        'Excluding 2020': gap(volatility_table(rets, drop_year=2020)[1]),
        '10-day window': gap(volatility_table(rets, window=10)[1]),
        '40-day window': gap(volatility_table(rets, window=40)[1]),
        'Spike rows included': gap(volatility_table(rets, drop_spikes=False)[1]),
    }
    for name, g in tests.items():
        print(f'{name}: {g:.4f}')
    print(bank_gap.round(4))


    imh = rets[rets['code'] == 'IMH'].copy()
    imh['vol_incl'] = imh['ret'].rolling(20).std()
    imh_ex = imh[~imh['spike_flag']].copy()
    imh_ex['vol_excl'] = imh_ex['ret'].rolling(20).std()

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    labels = ['falling', 'rising']
    values = [bank_avg.loc[l, 'avg_vol'] for l in labels]
    axes[0, 0].bar(labels, values, color=['steelblue', 'firebrick'])
    for i, v in enumerate(values):
        axes[0, 0].text(i, v + 0.0005, f'{v:.4f}', ha='center')
    axes[0, 0].set_title(f'Bank average volatility is higher in rising-NPL years (gap {primary_gap:.4f})')
    axes[0, 0].set_xlabel('NPL year label')
    axes[0, 0].set_ylabel('Average 20-day volatility of daily returns')
    axes[0, 0].grid(True, alpha=0.3, axis='y')


    colors = ['firebrick' if g > 0 else 'steelblue' for g in bank_gap]
    axes[0, 1].barh(bank_gap.index, bank_gap.values, color=colors)
    axes[0, 1].axvline(0, color='black', linewidth=0.8)
    axes[0, 1].set_title(f'{n_higher} of {n_banks} banks are more volatile in rising-NPL years')
    axes[0, 1].set_xlabel('Rising minus falling average volatility')
    axes[0, 1].grid(True, alpha=0.3, axis='x')

    names = list(tests.keys())
    vals = list(tests.values())
    axes[1, 0].barh(names, vals, color='grey')
    for i, v in enumerate(vals):
        axes[1, 0].text(v + 0.00005, i, f'{v:.4f}', va='center')
    axes[1, 0].set_title('Gap is stable across windows and spikes, but halves without 2020')
    axes[1, 0].set_xlabel('Rising minus falling average volatility')
    axes[1, 0].grid(True, alpha=0.3, axis='x')

   
    ax = axes[1, 1]
    ax.plot(imh['date'], imh['vol_incl'], color='grey', label='Spike rows included')
    ax.plot(imh_ex['date'], imh_ex['vol_excl'], color='blue', label='Spike rows excluded (primary)')
    ax.axvspan(pd.Timestamp('2024-08-21'), pd.Timestamp('2024-09-17'),
               color='red', alpha=0.1, label='20-day window after the spike')
    ax.set_title('IMH volatility jumps for 20 days after the unexplained August 2024 trade')
    ax.set_xlabel('Date')
    ax.set_ylabel('20-day volatility')
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)

    fig.suptitle('NPL stress and bank share price volatility, NSE banks 2020-2024', fontsize=14)
    plt.tight_layout()
    os.makedirs('charts', exist_ok=True)
    fig.savefig(OUT, dpi=300)
    plt.show()