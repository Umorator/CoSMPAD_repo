import pandas as pd
import streamlit as st
import altair as alt
from pandas.api.types import is_string_dtype
import footer
import os

st.set_page_config(
    page_title="Search",
    page_icon="book",
    layout="wide",
    initial_sidebar_state="expanded"
)

col1, col2 = st.columns([1, 1])
col1.title("Search")


def plot(df, column):
    # Updated order
    order = ['Sec/SPI', 'Sec/SPII', 'Tat/SPI', 'Tat/SPII', 'TM/Globular']

    if st.button('Display Figure', key="display_plot"):
        df = df[df.enzyme_activity != 'NR']
        df.enzyme_activity = df.enzyme_activity.astype(float)

        units = df.Units.unique()
        units_label = units[0] if len(units) > 0 else ""

        c = alt.Chart(df).mark_bar().transform_calculate(
            url='https://www.uniprot.org/uniprotkb?query=' + alt.datum['UniprotKB_SP']
        ).encode(
            alt.X('SP name:N', sort='-y', title='SP name'),
            alt.Y('enzyme_activity:Q', title=f'Enzyme Activity ({units_label})'),
            alt.Color('SP type:N', scale={"scheme": "dark2"}, sort=order),
            href='url:N',
            tooltip=['SP name:N', 'Promoter:N', 'sp_seq:N']
        )

        st.altair_chart(c, use_container_width=True)


# --- Load main dataset ---
df = pd.read_csv('CoSMPAD_v3.csv')

modification_container = st.container()
list_filters = ['Species', 'Host', 'Protein name', 'Promoter', 'SP name', 'Reference']

# --- Cascading Filtering ---
with modification_container:

    to_filter_columns = st.multiselect(
        "Filter dataframe on",
        list_filters,
        key='filters'
    )

    filtered_df = df.copy()

    for column in to_filter_columns:

        if is_string_dtype(filtered_df[column]):

            options = sorted(filtered_df[column].dropna().unique())

            selected_values = st.multiselect(
                f"Values for {column}",
                options
            )

            if selected_values:
                filtered_df = filtered_df[
                    filtered_df[column].isin(selected_values)
                ]

st.session_state['filtered_df'] = filtered_df


# --- Summary ---
st.subheader('Filter(s) Result:')
st.markdown(
    f"This file contains {filtered_df.shape[0]} SPs for "
    f"{len(filtered_df['UniprotKB/NCBI_POI'].unique())} Protein(s) and "
    f"{len(filtered_df['Promoter'].unique())} Promoter(s)."
)


# --- Plot ---
if (
    not filtered_df.empty and
    len(filtered_df['Protein name'].unique()) == 1 and
    len(filtered_df['Host'].unique()) == 1
):
    plot(filtered_df, 'Protein name')


# --- Buttons ---
col1, col2, col3 = st.columns([1, 1, 1])

# Download filtered main dataset
with col1:
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download data as CSV",
        data=csv_data,
        file_name='CoSMPAD_Result.csv',
        mime='text/csv'
    )


# --- Feature Download: compute only on click ---
def generate_feature_file():
    CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
    REPO_ROOT = os.path.dirname(CURRENT_DIR)
    path = os.path.join(REPO_ROOT, "Features_database", "sp_plus25.csv")

    if not os.path.exists(path):
        st.session_state['feature_data'] = None
        return

    filtered_df = st.session_state.get('filtered_df', pd.DataFrame())
    if filtered_df.empty:
        st.session_state['feature_data'] = None
        return

    df_feat = pd.read_csv(path)

    common_columns = set(filtered_df.columns) & set(df_feat.columns)
    for col_name in common_columns:
        df_feat = df_feat[df_feat[col_name].isin(filtered_df[col_name].unique())]

    if not df_feat.empty:
        st.session_state['feature_data'] = df_feat.to_csv(index=False).encode("utf-8")
    else:
        st.session_state['feature_data'] = None


with col2:
    if st.button("Download Features", on_click=generate_feature_file):

        if st.session_state.get('feature_data'):
            st.download_button(
                label="Click to Download",
                data=st.session_state['feature_data'],
                file_name="CoSMPAD_features_filtered.csv",
                mime="text/csv",
            )
        else:
            st.warning("No matching feature rows found.")


# Toggle dataframe display
with col3:
    if st.button("Display Dataframe"):
        st.session_state['show_dataframe'] = not st.session_state.get(
            'show_dataframe', False
        )

# Display dataframe
if st.session_state.get('show_dataframe', False):
    st.write("")
    colA, colB, colC = st.columns([1, 8, 1])
    with colB:
        st.dataframe(filtered_df, use_container_width=True)
    st.write("")


footer.display_footer()
