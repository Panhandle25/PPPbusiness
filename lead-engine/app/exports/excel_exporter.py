import pandas as pd

def export_leads(leads):

    df = pd.DataFrame(leads)

    df.to_excel(
        "output/plumbing_leads.xlsx",
        index=False
    )

    return "output/plumbing_leads.xlsx"