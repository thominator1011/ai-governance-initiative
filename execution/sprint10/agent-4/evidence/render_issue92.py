"""Render the review figure the Shiny app sends to the browser.

Run twice: once with the unpatched worktree on PYTHONPATH, once with the patch.
"""

import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, sys.argv[1])

from outlier_tool import plot  # noqa: E402
from outlier_tool.app_state import File  # noqa: E402

WHICH = sys.argv[2]
OUT = Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)


def flagged(file_obj, analyte):
    if hasattr(file_obj, 'automated_flagged_indices'):
        return file_obj.automated_flagged_indices(analyte)
    found = set()
    for entry in file_obj.get_od_results_for(analyte).values():
        result = entry['result']
        found.update(result[result.fillna(False)].index.tolist())
    return found


def load():
    df = pd.read_csv(OUT.parent / 'synthetic-wide.csv', parse_dates=['time'])
    file_obj = File('synthetic-wide.csv', df, 'none')
    file_obj.analyte_cols = ['pH', 'Temp']
    ph = file_obj.get_series('pH', 'pH')
    temp = file_obj.get_series('Temp', 'Temp')
    from outlier_tool import od_core

    file_obj.save_od_result(
        'pH', 'gross_range_test', result=od_core.gross_range_test(ph, 6, 9), params={'minimum': 6, 'maximum': 9}
    )
    file_obj.save_od_result(
        'pH',
        'z_score_test',
        result=od_core.z_score_test(ph, 2),
        params={'number_of_standard_deviations': 2},
    )
    file_obj.save_od_result(
        'Temp',
        'gross_range_test',
        result=od_core.gross_range_test(temp, 0, 30),
        params={'minimum': 0, 'maximum': 30},
    )
    return file_obj, df


def figure(file_obj, df, title):
    data = plot.build_plot_data(df, 'time', 'pH', None, file_obj=file_obj)
    fig, _status = plot.make_figure(data)
    fig.update_layout(title=title, margin=dict(t=60, b=40))
    return fig


def main_export_table(file_obj):
    """Main writes one outlier column. An override removes that row's labels."""
    df = file_obj.df.copy()
    df['pH_outlier'] = ''
    df['Temp_outlier'] = ''
    for analyte, col in (('pH', 'pH_outlier'), ('Temp', 'Temp_outlier')):
        overrides = set(file_obj.get_flag_overrides(analyte))
        labels = {}
        for (stored, method), entry in file_obj.od_results.items():
            if stored != analyte or entry['result'] is None:
                continue
            name = 'Plausible limits' if method == 'gross_range_test' else 'Extreme values'
            result = entry['result'].fillna(False)
            for idx in result[result].index.tolist():
                if idx in overrides:
                    continue
                labels.setdefault(idx, [])
                if name not in labels[idx]:
                    labels[idx].append(name)
        for idx, names in labels.items():
            df.at[idx, col] = '; '.join(names)
        for idx in file_obj.get_manual_flags(analyte):
            if idx in overrides:
                continue
            df.at[idx, col] = 'Manually flagged'
    keep = df.loc[df['pH_outlier'].ne('') | df['Temp_outlier'].ne(''), ['time', 'pH', 'Temp', 'pH_outlier', 'Temp_outlier']]
    return keep


def main():
    file_obj, df = load()
    figure(file_obj, df, 'Before any review').write_html(OUT / 'unreviewed.html', include_plotlyjs=True)

    multi = 10  # pH 14.0 fails both tests
    file_obj.toggle_flag('pH', [multi], flagged(file_obj, 'pH'))
    figure(file_obj, df, 'After one toggle of the point that failed two tests').write_html(
        OUT / 'after-toggle.html', include_plotlyjs=True
    )
    if WHICH == 'before':
        table = main_export_table(file_obj)
    else:
        table = plot.export_review_frame(file_obj)
        table = table.loc[
            table['pH_outlier'].ne('')
            | table['pH_automated_tests'].ne('')
            | table['pH_reviewer'].ne('')
            | table['Temp_outlier'].ne(''),
        ]
    table.to_html(OUT / 'export.html', index=False)
    (OUT / 'state.json').write_text(
        json.dumps(
            {
                'overrides': sorted(file_obj.get_flag_overrides('pH')),
                'manual': sorted(file_obj.get_manual_flags('pH')),
                'gross_still_true': bool(file_obj.get_od_result('pH', 'gross_range_test')['result'].loc[multi]),
                'z_still_true': bool(file_obj.get_od_result('pH', 'z_score_test')['result'].loc[multi]),
            }
        )
    )


if __name__ == '__main__':
    main()
