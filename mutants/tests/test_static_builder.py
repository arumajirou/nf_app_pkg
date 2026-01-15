from nf_app.builders.static_builder import build_static_df
from nf_app.feature_router import FeatureRouter


def test_build_static_df(sample_raw_df):
    static_df = build_static_df(sample_raw_df, FeatureRouter())
    assert set(static_df.columns) == {"unique_id", "stat_s1"}
    assert len(static_df) == 2
