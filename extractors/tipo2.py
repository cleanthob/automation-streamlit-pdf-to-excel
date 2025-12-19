import pandas as pd


def extract_tipo2(pdf):
    table_settings = {"vertical_strategy": "text", "horizontal_strategy": "text"}
    all_dfs = []

    for page in pdf.pages:
        table = page.extract_table(table_settings=table_settings)
        if not table:
            continue

        # Usar primeira linha como colunas
        columns = table[0]

        # Corrigir colunas vazias e duplicadas
        seen = {}
        for i, col in enumerate(columns):
            col = col.strip() if col else f"col{i}"
            if col in seen:
                seen[col] += 1
                col = f"{col}_{seen[col]}"
            else:
                seen[col] = 0
            columns[i] = col

        df = pd.DataFrame(table[1:], columns=columns)
        all_dfs.append(df)

    if all_dfs:
        return pd.concat(all_dfs, ignore_index=True)
    else:
        return pd.DataFrame()
