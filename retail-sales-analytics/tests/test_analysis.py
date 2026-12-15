from src.analysis import load_and_validate

def test_dataset_loads_and_reconciles():
    df = load_and_validate()
    assert len(df) == 8000
    assert df.order_id.is_unique
    assert df.discount_pct.between(0, 1).all()
    assert (df.quantity >= 0).all()
    assert (df.profit.round(2) == (df.sales - df.cost).round(2)).all()
