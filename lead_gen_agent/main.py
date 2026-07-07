import asyncio
import sys
import pandas as pd
from lead_gen_agent.scraper import get_search_results, scrape_website_description
from lead_gen_agent.llm_handler import qualify_lead

async def run_agent(niche, num_results=5):
    print(f"\n🚀 Starting Lead Generation Agent for niche: '{niche}'")

    # 1. Search for potential leads
    print(f"🔍 Searching for leads on DuckDuckGo...")
    search_query = f"{niche} businesses"
    results = await get_search_results(search_query)

    if not results:
        print("❌ No results found. Try a different query.")
        return

    leads = results[:num_results]
    print(f"✅ Found {len(leads)} potential candidates.\n")

    qualified_leads = []

    # 2. Process each lead
    for i, lead in enumerate(leads):
        print(f"[{i+1}/{len(leads)}] Processing: {lead['title']}")

        # Scrape website for more info
        description = await scrape_website_description(lead['url'])

        # Qualify with LLM
        qualification = qualify_lead(lead['title'], description, niche)

        qualified_leads.append({
            "Business Name": lead['title'],
            "URL": lead['url'],
            "Description": description,
            "Score": qualification['score'],
            "Reasoning": qualification['reason']
        })

    # 3. Save and Display results
    df = pd.DataFrame(qualified_leads)
    filename = f"leads_{niche.replace(' ', '_')}.csv"
    df.to_csv(filename, index=False)

    print(f"\n🎯 Lead Generation Complete!")
    print(f"📊 Results saved to {filename}")
    print("\n--- Top Qualified Leads ---")
    # Show leads with score >= 7 if possible, else show all
    try:
        top_leads = df.sort_values(by="Score", ascending=False).head(5)
        print(top_leads[["Business Name", "Score", "URL"]])
    except:
        print(df[["Business Name", "Score", "URL"]])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        niche = " ".join(sys.argv[1:])
    else:
        niche = input("Enter the niche/industry for lead generation: ")

    asyncio.run(run_agent(niche))
