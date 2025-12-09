import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew
from crewai.llm import LLM

# Load Groq
load_dotenv()
GROQ_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_KEY:
    print("❌ Add GROQ_API_KEY to .env!")
    exit(1)

print("✅ GROQ LOADED!")

# ✅ GROQ LLM
groq_llm = LLM(
    model="llama-3.1-8b-instant",
    api_key=GROQ_KEY,
    base_url="https://api.groq.com/openai/v1",
    temperature=0.1
)

print("✅ GROQ LLM READY!")

# 🧠 AGENTS
planner = Agent(
    role="Content Strategist",
    goal="Create perfect blog post outline and research plan",
    backstory="Expert content strategist who analyzes trends and creates viral outlines",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False
)

writer = Agent(
    role="Blog Writer",
    goal="Write engaging, professional blog posts",
    backstory="Award-winning blogger who converts outlines into compelling stories",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False
)

editor = Agent(
    role="Content Editor",
    goal="Polish blog posts to perfection",
    backstory="Senior editor who ensures grammar, flow, and brand voice perfection",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False
)

seo_agent = Agent(
    role="SEO Specialist",
    goal="Optimize blog posts for search engines",
    backstory="SEO expert who maximizes organic traffic and rankings",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False
)

print("✅ 4 AGENTS READY!")

# 📋 TASKS
def generate_blog(topic):
    # Task 1: Research & Outline
    plan_task = Task(
        description=f"""
        Create comprehensive blog post plan for "{topic}":
        1. Target audience analysis
        2. 5-7 SEO keywords (primary + long-tail)
        3. Detailed outline (H1, H2, H3 structure)
        4. 3-5 key statistics/data points
        5. Competitor content gaps
        6. Call-to-action strategy
        
        Output professional content brief.
        """,
        expected_output=f"Detailed content plan for {topic} blog post",
        agent=planner
    )

    # Task 2: Write Full Post
    write_task = Task(
        description=f"""
        Write COMPLETE blog post for "{topic}" using the plan above.
        Requirements:
        - 1200-1500 words
        - H1 title + 5-7 H2 sections
        - Engaging intro (hook + thesis)
        - Actionable insights
        - Professional tone
        - Internal linking structure
        - Strong conclusion + CTA
        
        Output FULL markdown blog post.
        """,
        expected_output=f"Complete {topic} blog post in markdown",
        agent=writer,
        context=[plan_task]
    )

    # Task 3: Edit & Polish
    edit_task = Task(
        description="""
        Edit the blog post above:
        ✓ Grammar, spelling, punctuation
        ✓ Sentence flow and readability
        ✓ Consistent tone and voice
        ✓ Remove fluff/repetition
        ✓ Improve transitions
        ✓ Enhance storytelling
        
        Output polished version.
        """,
        expected_output="Professionally edited blog post",
        agent=editor,
        context=[plan_task, write_task]
    )

    # Task 4: SEO Optimization
    seo_task = Task(
        description="""
        Optimize blog post for SEO:
        ✓ Meta title (60 chars)
        ✓ Meta description (160 chars)  
        ✓ Keyword placement (title, H1, H2, first 100 words)
        ✓ Internal/external links
        ✓ Image alt text suggestions
        ✓ Featured image recommendation
        ✓ Readability score 70+
        
        Output SEO-optimized final post + metadata.
        """,
        expected_output="SEO-optimized blog post ready for publishing",
        agent=seo_agent,
        context=[plan_task, write_task, edit_task]
    )

    # 🚀 CREW
    crew = Crew(
        agents=[planner, writer, editor, seo_agent],
        tasks=[plan_task, write_task, edit_task, seo_task],
        verbose=True
    )

    return crew.kickoff()

# 🎬 MAIN
if __name__ == "__main__":
    topic = input("Enter blog topic (or press Enter for 'AI in 2026'): ").strip()
    if not topic:
        topic = "AI Trends in 2026"
    
    print(f"\n🎯 Generating blog post: '{topic}'")
    print("⏳ This takes ~90 seconds...\n")
    
    result = generate_blog(topic)
    
    # 💾 SAVE
    filename = f"blog_{topic.replace(' ', '_').lower()}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(str(result))
    
    print(f"\n✅ BLOG POST SAVED: {filename}")
    print("📄 Ready for WordPress/Medium/Dev.to!")
    print("\n🚀 Features:")
    print("  ✓ 1200+ words")
    print("  ✓ SEO optimized") 
    print("  ✓ Professional editing")
    print("  ✓ Ready to publish")
