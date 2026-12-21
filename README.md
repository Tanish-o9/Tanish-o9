# Hi, I'm Tanish Kumar

### AI/ML Engineer • LLM Systems & Inference • Backend Engineering

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="card-dark.svg">
    <img src="card-light.svg" alt="Tanish Kumar, neofetch-style profile card" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/tanish-kumar-61553b385/"><img src="https://img.shields.io/badge/LinkedIn-tanish--kumar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://github.com/Tanish-o9/Tanish-o9/raw/main/assets/resume.pdf"><img src="https://img.shields.io/badge/Resume-PDF-374151?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Resume" /></a>
  <a href="mailto:tanishrajput673@gmail.com"><img src="https://img.shields.io/badge/Email-tanishrajput673%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://leetcode.com/u/Tanish_Kumar_123/"><img src="https://img.shields.io/badge/LeetCode-180%2B_Solved-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode" /></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=Tanish-o9&label=Profile%20Views&color=cfa355&style=flat-square" alt="Profile views" />
</p>

---

- **LLM Systems & Inference:** Built vLLM + FastAPI serving pipelines, KV cache memory profilers, and quantization/LoRA benchmarking tools (`QUANTORA`).
- **Data & Model Optimization:** Engineered end-to-end LLM data pipelines (validation, deduplication, PII detection, decontamination) and BERT-to-DistilBERT (`110M → 66M`) knowledge distillation.
- **Agentic AI & Tooling:** Shipped multi-agent engineering, code auditing, and MCP repository assistants (`SENTRIX`, `AI Auditor`, `RepoPilot`) with LangGraph, LangChain, and FAISS.
- **Backend & Cloud:** Production APIs and infrastructure with FastAPI, Django, PostgreSQL, Redis, Docker, AWS (EC2, S3), Jenkins, and Terraform — **B.Tech CSE @ AKGEC (8.50 CGPA)**, open to **AI/ML Engineer** and **Backend** internships.

---

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>QUANTORA</h3>
      <b>LLM benchmarking &amp; optimization platform</b>
      <p>Open-source platform to measure and improve LLM inference efficiency via quantization (INT8/INT4), LoRA, KV cache optimization, memory profiling, and latency analysis.</p>
      <p><b>Stack:</b> <code>Python</code> <code>PyTorch</code> <code>LoRA</code> <code>Quantization</code></p>
      <p>
        <a href="https://quantora-2ia4.vercel.app/"><img src="https://img.shields.io/badge/Live_Demo-cfa355?style=flat-square" alt="Live Demo" /></a>
        <a href="https://github.com/Tanish-o9/QUANTORA"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>High-Throughput LLM Serving</h3>
      <b>vLLM vs Hugging Face inference benchmark</b>
      <p>FastAPI + vLLM serving stack benchmarking naive Hugging Face inference against continuous batching and PagedAttention across 1–64 concurrent users with streaming TTFT profiling.</p>
      <p><b>Stack:</b> <code>FastAPI</code> <code>vLLM</code> <code>PagedAttention</code> <code>Python</code></p>
      <p>
        <a href="https://llm-serving.streamlit.app/"><img src="https://img.shields.io/badge/Live_Demo-cfa355?style=flat-square" alt="Live Demo" /></a>
        <a href="https://github.com/Tanish-o9/High-Throughput-LLM-Serving"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>LLM Data Engine</h3>
      <b>End-to-end LLM data &amp; fine-tuning pipeline</b>
      <p>Pipeline for schema validation, deduplication, quality filtering, PII detection, decontamination, and synthetic data generation, paired with LoRA fine-tuning and evaluation.</p>
      <p><b>Stack:</b> <code>Python</code> <code>LoRA</code> <code>Data Engineering</code></p>
      <p>
        <a href="https://llm-data-engine.streamlit.app/"><img src="https://img.shields.io/badge/Live_Demo-cfa355?style=flat-square" alt="Live Demo" /></a>
        <a href="https://github.com/Tanish-o9/LLM-Data-Engine"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>AI Auditor</h3>
      <b>Automated security &amp; readiness scanner for AI repos</b>
      <p>Scans AI application GitHub repositories for security flaws, leaked API keys, vulnerable dependencies, prompt-injection defenses, and production readiness with actionable fix prompts.</p>
      <p><b>Stack:</b> <code>FastAPI</code> <code>Next.js</code> <code>LangGraph</code> <code>Python</code></p>
      <p>
        <a href="https://ai-auditor-orpin.vercel.app"><img src="https://img.shields.io/badge/Live_Demo-cfa355?style=flat-square" alt="Live Demo" /></a>
        <a href="https://github.com/Tanish-o9/Ai-Auditor"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>SENTRIX</h3>
      <b>Autonomous multi-agent software engineering platform</b>
      <p>Multi-agent system that analyzes codebases, plans tasks, generates code, runs tests, debugs failures, and reviews diffs with human-in-the-loop approvals.</p>
      <p><b>Stack:</b> <code>Python</code> <code>Multi-Agent</code> <code>LangGraph</code></p>
      <p>
        <a href="https://sentrix-ai-ten.vercel.app/"><img src="https://img.shields.io/badge/Live_Demo-cfa355?style=flat-square" alt="Live Demo" /></a>
        <a href="https://github.com/Tanish-o9/sentrix.ai"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>Knowledge Distillation Lab</h3>
      <b>BERT-base (110M) → DistilBERT (66M)</b>
      <p>Distilled a 110M-parameter BERT-base teacher into a 66M-parameter DistilBERT student (40% fewer parameters) for 6-class emotion classification and faster CPU inference.</p>
      <p><b>Stack:</b> <code>PyTorch</code> <code>Transformers</code> <code>NLP</code></p>
      <p>
        <a href="https://knowledge-distillation.streamlit.app/"><img src="https://img.shields.io/badge/Live_Demo-cfa355?style=flat-square" alt="Live Demo" /></a>
        <a href="https://github.com/Tanish-o9/Knowledge-Distillation-Lab"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>KV Cache Memory Optimizer</h3>
      <b>KV cache profiling &amp; VRAM optimization</b>
      <p>Evaluates KV cache optimization strategies to quantify GPU memory savings, inference latency overhead, and output consistency across context lengths and batch sizes.</p>
      <p><b>Stack:</b> <code>Python</code> <code>PyTorch</code> <code>KV Cache</code></p>
      <p>
        <a href="https://github.com/Tanish-o9/KV-Cache-Memory-Optimizer"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>GitHub MCP Agent (RepoPilot)</h3>
      <b>MCP-powered repository intelligence assistant</b>
      <p>Model Context Protocol assistant enabling natural-language repository exploration, code analysis, issue tracking, and pull request insights.</p>
      <p><b>Stack:</b> <code>Python</code> <code>MCP</code> <code>LLMs</code> <code>Tool Calling</code></p>
      <p>
        <a href="https://github.com/Tanish-o9/GitHub-MCP-Agent"><img src="https://img.shields.io/badge/GitHub-24292f?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
      </p>
    </td>
  </tr>
</table>

<p align="right">
  <sub><a href="https://github.com/Tanish-o9?tab=repositories">View all repositories →</a></sub>
</p>

---

## Tech stack

<table>
  <tr>
    <td width="180"><b>Languages</b></td>
    <td>
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
      <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++" />
      <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" alt="C" />
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
      <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
    </td>
  </tr>
  <tr>
    <td width="180"><b>Agentic AI</b></td>
    <td>
      <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph" />
      <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" />
      <img src="https://img.shields.io/badge/CrewAI-FF5A5F?style=flat-square" alt="CrewAI" />
      <img src="https://img.shields.io/badge/Agno-111827?style=flat-square" alt="Agno" />
      <img src="https://img.shields.io/badge/MCP-000000?style=flat-square&logo=anthropic&logoColor=white" alt="MCP" />
      <img src="https://img.shields.io/badge/RAG-0F766E?style=flat-square" alt="RAG" />
      <img src="https://img.shields.io/badge/Tool_Calling-2563EB?style=flat-square" alt="Tool Calling" />
      <img src="https://img.shields.io/badge/AI_Memory-7C3AED?style=flat-square" alt="AI Memory" />
    </td>
  </tr>
  <tr>
    <td width="180"><b>LLM Systems &amp; Tuning</b></td>
    <td>
      <img src="https://img.shields.io/badge/vLLM-000000?style=flat-square" alt="vLLM" />
      <img src="https://img.shields.io/badge/PagedAttention-0F766E?style=flat-square" alt="PagedAttention" />
      <img src="https://img.shields.io/badge/KV_Cache-374151?style=flat-square" alt="KV Cache" />
      <img src="https://img.shields.io/badge/Quantization_(INT8%2FINT4)-4F46E5?style=flat-square" alt="Quantization" />
      <img src="https://img.shields.io/badge/PEFT_%2F_LoRA-FFB000?style=flat-square" alt="PEFT / LoRA" />
      <img src="https://img.shields.io/badge/Knowledge_Distillation-059669?style=flat-square" alt="Knowledge Distillation" />
      <img src="https://img.shields.io/badge/LLM_Guardrails-DC2626?style=flat-square" alt="LLM Guardrails" />
      <img src="https://img.shields.io/badge/LLM_Evaluation-374151?style=flat-square" alt="LLM Evaluation" />
    </td>
  </tr>
  <tr>
    <td width="180"><b>ML &amp; Deep Learning</b></td>
    <td>
      <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" />
      <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face Transformers" />
      <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
      <img src="https://img.shields.io/badge/NLP-2563EB?style=flat-square" alt="NLP" />
      <img src="https://img.shields.io/badge/LSTM_%2F_GRU-4B5563?style=flat-square" alt="LSTM / GRU" />
      <img src="https://img.shields.io/badge/Computer_Vision-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="Computer Vision" />
    </td>
  </tr>
  <tr>
    <td width="180"><b>Backend &amp; Frontend</b></td>
    <td>
      <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
      <img src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" alt="Django" />
      <img src="https://img.shields.io/badge/REST_APIs-0F766E?style=flat-square&logo=fastapi&logoColor=white" alt="REST APIs" />
      <img src="https://img.shields.io/badge/JWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white" alt="JWT" />
      <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React" />
      <img src="https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white" alt="Tailwind CSS" />
      <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />
    </td>
  </tr>
  <tr>
    <td width="180"><b>Data &amp; Vector Search</b></td>
    <td>
      <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
      <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis" />
      <img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white" alt="MongoDB" />
      <img src="https://img.shields.io/badge/FAISS-0467DF?style=flat-square" alt="FAISS" />
      <img src="https://img.shields.io/badge/ChromaDB-FF6F00?style=flat-square" alt="ChromaDB" />
      <img src="https://img.shields.io/badge/Supabase-3ECF8E?style=flat-square&logo=supabase&logoColor=white" alt="Supabase" />
      <img src="https://img.shields.io/badge/Firebase-FFCA28?style=flat-square&logo=firebase&logoColor=black" alt="Firebase" />
    </td>
  </tr>
  <tr>
    <td width="180"><b>Cloud &amp; DevOps</b></td>
    <td>
      <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
      <img src="https://img.shields.io/badge/AWS_(EC2%2C_S3)-232F3E?style=flat-square" alt="AWS" />
      <img src="https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white" alt="Jenkins" />
      <img src="https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white" alt="Terraform" />
      <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
      <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux" />
      <img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel" />
      <img src="https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="n8n" />
    </td>
  </tr>
</table>

---

## Education &amp; achievements

- **B.Tech in Computer Science &amp; Engineering** — Ajay Kumar Garg Engineering College (AKGEC), Ghaziabad (`8.50 CGPA`)
- **Cloud Computing Cell (CCC), AKGEC** — Active member building cloud-native and AI engineering projects
- **DSA &amp; Problem Solving** — `180+` problems solved on [LeetCode](https://leetcode.com/u/Tanish_Kumar_123/) (`100+ Medium`)
- **Hackathons** — LNMIIT Hackathon Finalist · Smart India Hackathon participant

---

## GitHub analytics

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Tanish-o9&show_icons=true&theme=tokyonight&hide_border=true&count_private=true" alt="GitHub stats" height="165" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Tanish-o9&layout=compact&theme=tokyonight&hide_border=true" alt="Most used languages" height="165" />
</p>

<p align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Tanish-o9&theme=tokyonight" alt="Profile details" />
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=Tanish-o9&theme=tokyo-night&hide_border=true&area=true" alt="Contribution activity graph" width="100%" />
</p>

<p align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=Tanish-o9&theme=tokyonight" alt="Top languages by repo" width="49%" />
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=Tanish-o9&theme=tokyonight" alt="Top languages by commit" width="49%" />
</p>

<p align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=Tanish-o9&theme=tokyonight" alt="Stats summary" width="49%" />
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=Tanish-o9&theme=tokyonight&utcOffset=5.5" alt="Most productive time of day" width="49%" />
</p>

---

<p align="center">
  <i>Open to AI/ML Engineer and Backend Engineering internships — reach out via <a href="mailto:tanishrajput673@gmail.com">Email</a> or <a href="https://www.linkedin.com/in/tanish-kumar-61553b385/">LinkedIn</a>.</i>
</p>
