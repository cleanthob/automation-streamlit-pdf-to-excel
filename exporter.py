import io


def dataframe_to_excel_bytes(df):
    output = io.BytesIO()
    df.to_excel(output, index=False)
    output.seek(0)
    return output
