import pandas as pd


def load_data(df: pd.DataFrame, output_path: str = "loaded_superstore.csv") -> pd.DataFrame:
    """
    Chuẩn hoá kiểu dữ liệu của DataFrame superstore và lưu ra file CSV.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame đầu vào sau bước extract.
    output_path : str, optional
        Đường dẫn file CSV đầu ra, mặc định là 'loaded_superstore.csv'.

    Returns
    -------
    pd.DataFrame
        DataFrame sau khi chuẩn hoá, giống với dữ liệu được lưu ra file.
    """
    df = df.copy()

    # Chuyển cột ngày sang kiểu datetime
    if "Order Date" in df.columns:
        df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    if "Ship Date" in df.columns:
        df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

    # Chuyển các cột phân loại sang category để tiết kiệm bộ nhớ
    categorical_cols = [
        "Ship Mode",
        "Customer ID",
        "Customer Name",
        "Segment",
        "Country",
        "City",
        "State",
        "Region",
        "Product ID",
        "Category",
        "Sub-Category",
        "Product Name",
    ]

    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].astype("category")

    # Lưu ra file CSV sau bước load
    df.to_csv(output_path, index=False)

    return df


