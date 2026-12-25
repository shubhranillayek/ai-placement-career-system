"""Capture report screenshots of the placement system.

Prereqs:
  - App running locally with a THROWAWAY database (demo placement.db untouched):
        DATABASE=/tmp/placement-shots.db PORT=5050 .venv/bin/python app.py
  - Playwright installed in the project venv:  .venv/bin/pip install playwright
    (uses the Chromium already cached in ~/.cache/ms-playwright if present)

The script logs in with the README demo accounts and creates a few real
applications through the UI (student applies -> company shortlists/places)
so the company and TPO screens show realistic data instead of empty states.

Run:  .venv/bin/python docs/screenshots/capture-screenshots.py
"""
import glob
import os
import sys

from playwright.sync_api import sync_playwright

BASE = os.environ.get("BASE_URL", "http://127.0.0.1:5050")
OUT = os.path.dirname(os.path.abspath(__file__))


def chromium_path():
    hits = sorted(glob.glob(os.path.expanduser(
        "~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome")))
    return hits[-1] if hits else None


def shot(page, name):
    path = os.path.join(OUT, name)
    page.screenshot(path=path, full_page=True)
    text = " ".join(page.inner_text("body").split())[:110]
    print(f"{name:32s} {page.url.replace(BASE, ''):28s} | {text}")


def login(page, email, password):
    page.goto(BASE + "/login")
    page.fill("input[name=email]", email)
    page.fill("input[name=password]", password)
    page.click("button:has-text('Login')")
    page.wait_for_load_state("networkidle")


def logout(page):
    page.goto(BASE + "/logout")
    page.wait_for_load_state("networkidle")


def apply(page, job_id):
    page.goto(f"{BASE}/jobs/{job_id}")
    btn = page.locator("button:has-text('Apply now')")
    if btn.count():
        btn.first.click()
        page.wait_for_load_state("networkidle")
        print(f"  applied to job {job_id}:",
              " ".join(page.inner_text("body").split())[:90])
    else:
        print(f"  job {job_id}: no Apply button (already applied / ineligible)")


def main():
    exe = chromium_path()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})

        # public pages
        page.goto(BASE + "/")
        shot(page, "01-home.png")
        page.goto(BASE + "/login")
        shot(page, "02-login.png")

        # student flow (demo student from README)
        login(page, "rahul@student.local", "student123")
        page.goto(BASE + "/jobs")
        shot(page, "04-jobs-list.png")
        page.goto(BASE + "/jobs/1")          # Python Developer Trainee
        shot(page, "05-job-detail-ats-match.png")
        page.goto(BASE + "/jobs/3")          # Data Analyst: skill gap + roadmap
        shot(page, "06-job-detail-skill-gap.png")
        apply(page, 1)
        apply(page, 3)
        page.goto(BASE + "/dashboard")
        shot(page, "03-student-dashboard.png")
        page.goto(BASE + "/my-applications")
        shot(page, "07-my-applications.png")
        page.goto(BASE + "/jobs/1/interview")
        shot(page, "08-mock-interview.png")
        logout(page)

        # second student applies to the same drive (applicant ranking)
        login(page, "priya@student.local", "student123")
        apply(page, 1)
        apply(page, 5)
        logout(page)

        # company flow: dashboard + applicants, then shortlist / place
        login(page, "tech@technova.local", "company123")
        page.goto(BASE + "/dashboard")
        shot(page, "09-company-dashboard.png")
        page.goto(BASE + "/jobs/1/applicants")
        forms = page.locator("form[action^='/applications/']")
        print(f"  applicants on job 1: {forms.count()}")
        if forms.count() >= 2:
            forms.nth(0).locator("select[name=status]").select_option("Shortlisted")
            forms.nth(0).locator("button").click()
            page.wait_for_load_state("networkidle")
            forms = page.locator("form[action^='/applications/']")
            forms.nth(1).locator("select[name=status]").select_option("Placed")
            forms.nth(1).locator("button").click()
            page.wait_for_load_state("networkidle")
        shot(page, "10-company-applicants.png")
        logout(page)

        # TPO / admin flow
        login(page, "admin@placement.local", "admin123")
        page.goto(BASE + "/dashboard")
        shot(page, "11-tpo-admin-dashboard.png")
        logout(page)

        browser.close()
    print("done ->", OUT)


if __name__ == "__main__":
    sys.exit(main())
