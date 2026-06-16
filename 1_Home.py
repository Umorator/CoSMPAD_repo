import pandas as pd
import streamlit as st
import plotly.express as px
import base64
import footer



df = pd.read_csv('CoSMPAD_v3.csv')


st.set_page_config(
    page_title="Home",
    page_icon="book",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.image("Fig_1_Abstract.png")

st.title("About")

# Add CSS for justified text
st.markdown(
    """
    <style>
    .justify {
        text-align: justify;
        font-size: 18px;
        line-height: 1.8;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="justify">
    Protein transport across biological membranes is crucial for processes such as protein 
    sorting and secretion. Signal peptides (SPs) direct proteins to the translocation 
    machinery and influence their folding and synthesis rates. Efficient protein secretion 
    is highly valuable for industrial applications, as it simplifies purification and 
    reduces production costs. However, achieving high-yield secretion is complex, influenced 
    by factors like vector choice, cultivation conditions, and codon usage, often requiring 
    labor-intensive approaches such as SP mutagenesis or library screening.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="justify">
    The Comparative Secretory Microbial Preprotein Activity Database (CoSMPAD) addresses 
    these challenges by consolidating over 20 types of experimental data from secreted 
    proteins and their corresponding SPs across 50 proteins. Each entry includes detailed 
    sequence features, supporting the development of analytical and predictive models. 
    CoSMPAD serves as a comprehensive reference for recombinant protein research and 
    enables in-depth studies of protein secretion dynamics.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="justify">
    For feature extraction and SP type predictive capabilities visit: 
    <a href="https://github.com/Umorator/CoSMPAD_tools" target="_blank">
    https://github.com/Umorator/CoSMPAD_tools
    </a>
    </div>
    """,
    unsafe_allow_html=True
)
#Species distribution -----------------------------------
st.title('Statistics')

col1, col2, col3 = st.columns([0.3, 1, 0.3])

a = pd.DataFrame(df.Species.value_counts()).reset_index()
a.columns = ['Species','Values']


fig = px.pie(a, values='Values', names='Species', title='Species Distribution')
fig.update_traces(textposition='inside')
col2.plotly_chart(fig)

#Protein distribution ------------------------------------
col1, col2, col3 = st.columns([0.3, 1, 0.3])

b = pd.DataFrame(df['Protein name'].value_counts()).reset_index()
b.columns = ['Proteins','Values']

fig2 = px.pie(b, values='Values', names='Proteins', title='Proteins Distribution')
fig2.update_traces(textposition='inside')

col2.plotly_chart(fig2)


#Promoter distribution ------------------------------------
col1, col2, col3 = st.columns([0.3, 1, 0.3])

c = pd.DataFrame(df['Promoter'].value_counts()).reset_index()
c.columns = ['Promoter','Values']

fig3 = px.pie(c, values='Values', names='Promoter', title='Promoter Distribution')
fig3.update_traces(textposition='inside')
col2.plotly_chart(fig3)


#SP type distribution ------------------------------------
col1, col2, col3 = st.columns([0.3, 1, 0.3])

d = pd.DataFrame(df['SP type'].value_counts()).reset_index()
d.columns = ['SP type','Values']

fig4 = px.pie(d, values='Values', names='SP type', title='SP type Distribution')
fig4.update_traces(textposition='inside')

col2.plotly_chart(fig4)

# Prepare cultivation flask data for pie chart -------------------

# Keep NR as its own category
df['cultivation_flask'] = df['cultivation_flask'].fillna('NR')

# Combine 'flasks' and 'shake flask' into one category
df['cultivation_flask'] = df['cultivation_flask'].replace({'flasks': 'Shake Flask', 
                                                           'shake flask': 'Shake Flask'})

# Replace 'NR' with 'NR (Not Reported)' in the label
df['cultivation_flask'] = df['cultivation_flask'].replace({'NR': 'NR (Not Reported)'})

# Count the occurrences for the pie chart
flask_counts = df['cultivation_flask'].value_counts().reset_index()
flask_counts.columns = ['Cultivation Flask', 'Count']

# Plot pie chart ---------------------------------------------------
col1, col2, col3 = st.columns([0.3, 1, 0.3])

fig = px.pie(
    flask_counts,
    names='Cultivation Flask',
    values='Count',
    title='Cultivation Flask Distribution'
)
fig.update_traces(textposition='inside', textinfo='percent+label')

col2.plotly_chart(fig)

footer.display_footer()

