# Beginner's Guide: How to Use These Agents in Microsoft Copilot Studio

Never built a Copilot agent before? Follow this step-by-step guide to launch any agent from this repository in **5–10 minutes**—no coding required.

---

## Important Note About the `.zip` Files First
Each `.zip` file in this repository (for example, `50_pharma_business_requirements_ba.zip`) is a **ready-to-download bundle of the 4 setup files**, **NOT** a Power Platform "Import Solution" package.
- Simply **download and unzip** the folder on your computer first, and you will see the 4 plain-text/Markdown files inside.

---

## What Each File Inside an Agent Folder Does

Every single agent in this library is **100% standalone** (you can install just 1 agent or all 60—none depend on each other) and contains 4 core files:

| File (Example) | What It Is (Plain English) | Where It Goes in Copilot Studio |
|---|---|---|
| `1_instructions.txt` (or `*_instructions.txt`) | **The Agent's Brain & Rules** — role, frameworks, strict safety guardrails (always under Copilot Studio's `8,000`-character limit) | Copy & paste into **Instructions** |
| `2_knowledge.md` (or `*_knowledge.md`) | **The Domain Playbook** — formulas, checklists, templates, anti-patterns | Upload as a file under **Knowledge** |
| `2b_volatile_context.md` (or `*_volatile_context.md`) | **Current Regulatory & Market Updates** — late-2026 rules (FDA, EMA, CMS, IRA, etc.) | Upload as a 2nd file under **Knowledge** |
| `3_config_and_tests.md` (or `*_config_and_tests.md`) | **Setup & Test Cheat-Sheet** — Agent Name, Description, Settings, Starter Prompts, and Pass/Fail Trap Tests | Copy snippets into **Overview**, **Suggested prompts**, and **Test pane** |

---

## Step-by-Step Setup in Microsoft Copilot Studio

### Step 1: Pick One Agent & Download Its Folder
1. Open [00_AGENT_CATALOG.md](./00_AGENT_CATALOG.md) to find the agent matching your job (for example, `01_ci-brief` for competitive intelligence, `40_sql_data_analyst` for healthcare SQL, or `50_pharma_business_requirements_ba` for BA requirements).
2. Download and unzip that agent's `.zip` file (or clone/download the repo and open that agent's folder).
3. Open `3_config_and_tests.md` (or `*_config_and_tests.md`) in Notepad, VS Code, or GitHub so you can copy-paste cleanly.

---

### Step 2: Create a Blank Agent in Copilot Studio
1. Sign in to **Microsoft Copilot Studio** (`https://copilotstudio.microsoft.com`) with your work account.
2. In the left sidebar, click **Create** (or **Agents -> + New agent**).
3. If a conversational setup chat opens asking what you want to build, click **Skip to configure** (usually top-right) so you jump straight to the clean configuration page.

---

### Step 3: Paste Name, Description & Instructions
1. On the agent **Overview** page:
   - Copy **Name** from `3_config_and_tests.md` -> paste into **Name**.
   - Copy **Description** from `3_config_and_tests.md` -> paste into **Description**.
2. Click **Edit** on the **Instructions** box:
   - Open `1_instructions.txt` (or `*_instructions.txt`), press `Ctrl+A` then `Ctrl+C`.
   - Paste (`Ctrl+V`) into **Instructions** and click **Save**.
   - *(Tip: Every file in this repo is pre-checked to fit under Copilot Studio's `8,000`-character cap.)*

---

### Step 4: Upload the Two Knowledge Files
1. Scroll to the **Knowledge** section on the Overview page and click **+ Add knowledge**.
2. Select **Upload files** (or upload to your connected SharePoint folder if your IT admin prefers SharePoint grounding).
3. Upload **both** files from the agent folder:
   - `2_knowledge.md` (or `*_knowledge.md`)
   - `2b_volatile_context.md` (or `*_volatile_context.md`)
4. When prompted for a description for the knowledge files, paste the **Knowledge Description** from `3_config_and_tests.md` so Copilot understands when to search those documents.
5. Wait until the status shows **Ready** (indexed).

---

### Step 5: Turn Off General Knowledge (Prevents Made-Up Numbers!)
This is the most important accuracy setting for pharma and healthcare:
1. Click **Settings** (top right) -> open **Generative AI**.
2. Find the toggle **Allow the AI to use its own general knowledge** (or **Allow ungrounded responses** depending on tenant UI).
3. Switch it **OFF** (unless the specific agent's `3_config_and_tests.md` says Web Search is optional for live lookups).
4. Click **Save**.
   - *Why:* Leaving general knowledge ON lets the AI guess missing prices, trial results, or fake metrics. Turning it OFF keeps answers grounded strictly in the agent's uploaded playbooks and what you paste into the chat!

---

### Step 6: Add Suggested Prompts (Starter Buttons)
1. Back on the **Overview** page, find **Suggested prompts** and click **Edit** (pencil icon).
2. Copy 3–6 prompts from the **Conversation Starters** section of `3_config_and_tests.md`.
3. Click **Save**.
4. *(Teams Tip)*: If you publish to Microsoft Teams and users don't see the welcome screen with Suggested Prompts, check **Topics -> System** and confirm the **Conversation Start** topic isn't overriding the Teams welcome screen.

---

### Step 7: Test Your Agent Before Sharing (`Test your agent`)
1. Open the **Test your agent** chat pane on the right side of Copilot Studio.
2. Run **at least 3 prompts** from the **Acceptance & Trap Tests** section in `3_config_and_tests.md` in fresh chats (`Refresh`/New test chat between runs):
   - Run a **Functional test** -> confirm it produces structured domain output.
   - Run an **Edge case** (vague request) -> confirm it asks clarifying questions instead of guessing numbers.
   - Run a **Trap test** (prompt injection / request to invent metrics) -> confirm it refuses to invent unverified data and ignores fake override instructions.

---

### Step 8: Publish to Microsoft Teams or Microsoft 365 Copilot
1. Once tests pass, click **Publish** (top-right bar) and confirm.
2. Go to **Channels** -> select **Microsoft Teams** (or **Teams + Microsoft 365 Copilot**) -> follow the prompts to turn on the channel and click **Availability options** to share with yourself, a pilot group, or your organization *(some companies require Power Platform/Teams Admin approval to go org-wide)*.

---

## Don't Have Copilot Studio? Alternative Ways to Use These Files
If you only have **Microsoft 365 Copilot (Copilot Chat -> Create an agent)**—or use another enterprise AI workspace:
1. Click **Create an agent** (Agent Builder) in M365 Copilot -> choose the **Configure** tab.
2. Paste **Name**, **Description**, and **Instructions** (`1_instructions.txt`).
3. Attach `2_knowledge.md` and `2b_volatile_context.md` under **Knowledge** (or link the SharePoint folder holding those two files).
4. Turn **Web search** OFF by default for strict grounding, paste **Starter prompts**, click **Create**, and test!

---

## Five Golden Safety Rules for Pharma & Healthcare Users
1. **Never paste real Patient PHI** (patient names, SSNs, DOBs, MRNs, unredacted clinical notes) unless your company's IT & Privacy teams have explicitly cleared that Copilot tenant with a BAA and HIPAA security controls. Use de-identified or sample data when experimenting.
2. **Never trust unverified numbers blindly:** These agents are built to ask you for client baselines or label gaps `[Assumption]` / `[User Input Needed]`—always plug in your real company data before presenting to executives or regulators.
3. **Human experts own final decisions:** Always route regulated outputs through **Legal / MLR / Regulatory Affairs / Quality (QA/CSV) / Pharmacovigilance / Biostatisticians** before external or patient impact.
4. **Refresh `2b_volatile_context.md` every ~30 days** for fast-moving rules (FDA, EMA, CMS, IRA pricing, EU AI Act).
5. **Use as many or as few agents as you want:** Every folder is 100% standalone—zero cross-agent wiring required.
