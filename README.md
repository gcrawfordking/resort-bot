# Resort-Bot 🏝️  
**Automated Multi-Account Instagram Posting System for Music Promotion**

---

## 📌 Overview

This project is a Python-based automation toolchain for promoting a band by posting visual+audio content across multiple burner-style Instagram accounts.

The long-term goal is to:
- Grow audio reach on IG via themed, niche accounts
- Promote streaming music via indirect links
- Build infrastructure to scale via automation or offshore VAs
- Learn/practice AI tools and pipelines (OpenAI, automation, etc.)

---

## 🛠️ Tech Stack

| Area | Tools |
|------|-------|
| Language | Python 3.10+ |
| API Integration | OpenAI API, Instagram Graph API |
| Storage | AWS S3 (media files), Google Sheets (VA handoff) |
| Automation | Cron, Local scripts (v1), Selenium (v2) |
| Data | SQLite or Postgres (local), `.env` for config |
| Media | FFmpeg, OpenAI captions, folder-driven asset system |

---

## 🚦 Milestones

### ✅ Milestone 1 – Local MVP (Instagram Posts Only)

- [x] Python server runs locally
- [x] S3 folder structure for audio + images
- [x] Combine image + audio into video (FFmpeg)
- [x] Call OpenAI API to generate captions/hashtags
- [x] Log posts and performance to local DB
- [x] Prepare for Instagram posting via Graph API (posts only, not Reels)

**Architecture:**

📁 src/
┣ 📁 prompts/ ← per-account prompt templates
┣ 📁 media/
┃ ┣ 📁 images/
┃ ┣ 📁 audio/
┣ 📁 pipeline/
┃ ┣ video.py ← FFmpeg video merger
┃ ┣ caption.py ← OpenAI integration
┃ ┣ instagram_post.py ← IG API POST logic
┣ 📁 db/
┃ ┣ database.py ← ORM or raw SQL for post + account logging
┣ main.py
📁 .env ← secrets + config

---

### 🧪 Milestone 2 – VA Handoff + Reels + TikTok

- [ ] Add offshore VA flow for Reels (manual browser uploads)
- [ ] Expand asset output to include TikTok-formatted videos
- [ ] Store asset + caption output to Google Drive
- [ ] Sync Google Sheet checklist for VA post-tracking
- [ ] Begin account warming / activity logging

---

### 🚀 Milestone 3 – Scaling & Multi-Account Management

- [ ] Add multi-account support + config profiles
- [ ] Add scraping of related IG profiles for audience growth
- [ ] Implement “themed content” clusters (sunsets, weird hotels, NYC)
- [ ] Incorporate post recycling, remixing, and asset tagging
- [ ] Targeted audience poaching via follow bot or custom ads (devious growth tactic)

---

## 🎯 Growth Strategy Summary

- Post 1x/day per themed burner account
- Use “Original Audio” (uploaded) to increase band discoverability
- Alternate music: 50% band, 50% non-band for authenticity
- Burner accounts include no direct links to main band page
- Future Reels will use IG music library + VAs for manual upload
- Future automation may include Twitter, YouTube Shorts, Threads

---

## 📦 Future Enhancements

- Integrate AI image or video generation (for fully automated “AI-themed” account)
- Move from local to AWS ECS for hosting (once pipeline stable)
- Create dashboard for tracking growth, performance, reach
- Add retry queues, failure handling, throttling, etc.

---

## ⚠️ Legal & Platform Compliance

- Some parts of this architecture (e.g., browser automation, burner accounts) may violate platform terms of service.
- Use responsibly and at your own risk.

---

## 🧑‍💻 Dev Notes

- IDE: VSCode recommended
- Run main process:
  ```bash
  python src/main.py
