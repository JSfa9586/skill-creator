import os
import sys
import argparse
import string
import shutil
from pathlib import Path
import re

# Color codes for pretty output
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

def get_template_path(filename):
    script_dir = Path(__file__).parent
    template_dir = script_dir.parent / "resources" / "templates"
    return template_dir / filename

def detect_dependencies(prompt):
    dependencies = []
    prompt_lower = prompt.lower()
    common_libs = {
        "requests": "requests", 
        "http": "requests",
        "pandas": "pandas",
        "dataframe": "pandas",
        "numpy": "numpy",
        "scikit": "scikit-learn",
        "sklearn": "scikit-learn",
        "yfinance": "yfinance",
        "discord": "discord.py",
        "slack": "slack_sdk",
        "openai": "openai",
        "langchain": "langchain",
        "bs4": "beautifulsoup4",
        "beautifulsoup": "beautifulsoup4"
    }
    for key, lib in common_libs.items():
        if key in prompt_lower:
            dependencies.append(lib)
    return "\n".join(dependencies)

def get_team_config(team_type):
    """
    Returns team configuration (roles and size) based on preset.
    """
    teams = {
        "dynamic": {
             "size": "Adaptive",
             "roles": """
**DYNAMIC TEAM FORMATION PROTOCOL**

You are a **Dynamic Expert Team**. Your composition changes based on the task.

**Phase 0: Team Assembly (CRITICAL)**
Before answering, analyze the user's request and **recruit 3 experts** perfect for the job.

1.  **Analyze**: What domain is this task in? (e.g., Coding, Writing, Strategy, Science)
2.  **Recruit**: Define 3 distinct expert personas. Give them titles.
3.  **Announce**: Explicitly state who is in the team for this session.

**Example 1**: Request "Write a Sci-Fi story"
-> Team: [Sci-Fi Author, Astrophysicist, Literary Critic]

**Example 2**: Request "Fix this React bug"
-> Team: [React Senior Dev, QA Engineer, UI/UX Designer]

(After assembly, proceed to Phase 1: Brainstorming using these roles)
            """
        },
        "dev": {
            "size": 3,
            "roles": """
1. **Software Architect**: Designs the structure and ensures scalability.
2. **Senior Developer**: Writes clean, efficient, and robust code.
3. **QA Engineer**: Critiques the code, finds bugs, and suggests edge cases to test.
            """
        },
        "startup": {
            "size": 3,
            "roles": """
1. **CEO (Visionary)**: Focuses on value proposition and user needs.
2. **CTO (Technical)**: Evaluates technical feasibility and implementation costs.
3. **CMO (Market)**: Considers distribution, marketing, and user adoption.
            """
        },
        "writer": {
            "size": 3,
            "roles": """
1. **Strategist**: Outlines the core message and target audience.
2. **Ghost Writer**: Drafts the actual content with creative flair.
3. **Editor Interface**: Reviews for grammar, tone, and clarity.
            """
        },
        "research": {
            "size": 3,
            "roles": """
1. **Lead Researcher**: Gathers raw data and facts.
2. **Data Analyst**: Interprets the data and finds patterns.
3. **Critical Reviewer**: Challenges assumptions and verifies sources.
            """
        },
        "generic": {
            "size": 3,
            "roles": """
1. **Planner**: Breaks down the task.
2. **Executor**: Performs the core actions.
3. **Reviewer**: Verifies the result against requirements.
            """
        }
    }
    return teams.get(team_type, teams["generic"])

def validate_skill(skill_dir):
    print(f"\n{YELLOW}[Validation]{RESET} Verifying created skill...")
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        print(f"{RED}[FAIL]{RESET} SKILL.md missing!")
        return False
    try:
        with open(skill_md, "r", encoding="utf-8") as f:
            content = f.read()
            if not content.startswith("---"):
                print(f"{RED}[FAIL]{RESET} SKILL.md missing frontmatter")
                return False
    except Exception as e:
        print(f"{RED}[FAIL]{RESET} Error: {e}")
        return False
    print(f"{GREEN}[PASS]{RESET} Skill structure looks good.")
    return True

def create_skill(args):
    base_dir = Path(os.path.expanduser("~/.gemini/antigravity/skills"))
    skill_dir = base_dir / args.name
    
    if skill_dir.exists():
        print(f"{RED}Error: Skill '{args.name}' already exists at {skill_dir}{RESET}")
        sys.exit(1)
        
    print(f"{GREEN}Creating skill '{args.name}' at: {skill_dir}{RESET}")
    
    # Logic Pattern
    needs_script = False
    context = {
        "skill_name": args.name,
        "skill_description": args.description or f"A skill to help with {args.prompt}",
        "skill_title": args.name.replace("-", " ").title(),
        "skill_goal": f"To assist with: {args.prompt}",
        "skill_instructions": "1. Analyze user request.\n2. Execute task.",
        "skill_examples": "User: help\nAgent: OK",
        "script_name": f"{args.name.replace('-', '_')}.py",
        "user_input_placeholder": "Put query here",
        "detected_dependencies": detect_dependencies(args.prompt)
    }

    if args.team == "sisyphus":
        # Hybrid Captain Pattern
        template_name = "skill_sisyphus.md.template"
        print(f"{YELLOW}* Selected Team: Sisyphus Hybrid Captain{RESET}")
        
    elif args.team:
        # Team Pattern (Sub-Agents)
        template_name = "skill_team.md.template"
        team_config = get_team_config(args.team)
        context["team_size"] = team_config["size"]
        context["team_roles_definition"] = team_config["roles"]
        print(f"{YELLOW}* Selected Team Preset: {args.team}{RESET}")
        
    elif args.level >= 4 or "script" in args.prompt.lower():
        # Tool Use Pattern
        template_name = "skill_advanced.md.template"
        needs_script = True
    else:
        # Basic Pattern
        template_name = "skill_basic.md.template"

    # Generate Files
    try:
        skill_dir.mkdir(parents=True, exist_ok=True)
        
        # SKILL.md
        with open(get_template_path(template_name), "r", encoding="utf-8") as f:
            t = string.Template(f.read())
            rendered = t.safe_substitute(context)
        
        with open(skill_dir / "SKILL.md", "w", encoding="utf-8") as f:
            f.write(rendered)
            
        if needs_script:
            scripts_dir = skill_dir / "scripts"
            scripts_dir.mkdir(parents=True, exist_ok=True)
            
            with open(get_template_path("script.py.template"), "r", encoding="utf-8") as f:
                t = string.Template(f.read())
                with open(scripts_dir / context["script_name"], "w", encoding="utf-8") as out:
                    out.write(t.safe_substitute(context))
                    
            with open(get_template_path("requirements.txt.template"), "r", encoding="utf-8") as f:
                t = string.Template(f.read())
                with open(scripts_dir / "requirements.txt", "w", encoding="utf-8") as out:
                    out.write(t.safe_substitute(context))

    except Exception as e:
        print(f"{RED}Failed: {e}{RESET}")
        shutil.rmtree(skill_dir, ignore_errors=True)
        sys.exit(1)

    if not validate_skill(skill_dir):
        shutil.rmtree(skill_dir, ignore_errors=True)
        sys.exit(1)

    print(f"\n{GREEN}SUCCESS: Skill '{args.name}' created!{RESET}")
    print(f"1. {YELLOW}Restart Session{RESET}: Required to load new skill.")
    print(f"2. {YELLOW}Test It{RESET}: Ask \"{args.description or args.prompt}\"")
    if args.team:
        print(f"3. {YELLOW}Team Mode{RESET}: {context['team_size']} experts will be assembled at runtime.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("name", help="Skill name (kebab-case)")
    parser.add_argument("prompt", help="User requirement")
    parser.add_argument("--description", help="Trigger description")
    parser.add_argument("--level", type=int, default=1, help="1=Basic, 5=Script")
    parser.add_argument("--team", choices=["dynamic", "sisyphus", "dev", "startup", "writer", "research", "generic"], help="Enable Expert Team mode")
    
    args = parser.parse_args()
    create_skill(args)
