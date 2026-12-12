# SPDX-License-Identifier: AGPL-3.0-only
"""Check the questions and answers of vint-data.

    python3 tools/check.py                      check every file
    python3 tools/check.py --stats              and print how many questions have an answer
    python3 tools/check.py --author LOGIN FILE...
                                                also check that the answers among FILE
                                                (the files a pull request changes) are
                                                signed by LOGIN, the pull request's author
"""
import argparse
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = ("basics", "transport", "routing-dns", "crypto", "security", "radio", "access-control")
LANGS = ("fr", "en")
QUESTION_ID = re.compile(r"^([a-z-]+)-(\d{2,3})$")
LOGIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")
MIN_ANSWER, MAX_ANSWER = 200, 5000

errors = []


def error(path, msg):
    errors.append(f"{os.path.relpath(path, ROOT)}: {msg}")


def load_questions():
    questions = {}
    qdir = os.path.join(ROOT, "questions")
    for name in sorted(os.listdir(qdir)):
        path = os.path.join(qdir, name)
        if not name.endswith(".yaml"):
            error(path, "questions are .yaml files")
            continue
        try:
            with open(path, encoding="utf-8") as f:
                q = yaml.safe_load(f)
        except yaml.YAMLError as e:
            error(path, f"not valid YAML: {e}")
            continue
        if not isinstance(q, dict):
            error(path, "expected the fields id, lang, topic, question, variants")
            continue
        unknown = set(q) - {"id", "lang", "topic", "question", "variants"}
        if unknown:
            error(path, f"unknown field(s): {', '.join(sorted(unknown))}")
        qid = q.get("id")
        m = QUESTION_ID.match(str(qid))
        if not m:
            error(path, "id must look like <topic>-<number>, e.g. transport-13")
            continue
        if name != f"{qid}.yaml":
            error(path, f"the file must be named {qid}.yaml")
        if m.group(1) not in TOPICS or q.get("topic") != m.group(1):
            error(path, f"topic must be one of {', '.join(TOPICS)} and match the id")
        if q.get("lang") not in LANGS:
            error(path, f"lang must be one of {', '.join(LANGS)}")
        if not isinstance(q.get("question"), str) or not q["question"].strip():
            error(path, "question is missing")
        variants = q.get("variants", [])
        if not isinstance(variants, list) or not all(isinstance(v, str) and v.strip() for v in variants):
            error(path, "variants must be a list of questions")
        questions[qid] = q
    return questions


def front_matter(text):
    """The key: value lines between the first two '---' lines, and the rest."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            meta = {}
            for line in lines[1:i]:
                if line.strip():
                    key, sep, value = line.partition(":")
                    if not sep:
                        return None, text
                    meta[key.strip()] = value.strip()
            return meta, "\n".join(lines[i + 1:]).strip()
    return None, text


def check_answers(questions):
    answered = set()
    adir = os.path.join(ROOT, "answers")
    for qid in sorted(os.listdir(adir)):
        qpath = os.path.join(adir, qid)
        if qid.startswith(".") or not os.path.isdir(qpath):
            continue
        if qid not in questions:
            error(qpath, f"no question has the id {qid}")
            continue
        for name in sorted(os.listdir(qpath)):
            path = os.path.join(qpath, name)
            before = len(errors)
            login = name[:-3] if name.endswith(".md") else ""
            if not LOGIN.match(login):
                error(path, "an answer is answers/<question id>/<your GitHub login>.md")
                continue
            with open(path, encoding="utf-8") as f:
                meta, body = front_matter(f.read())
            if meta is None:
                error(path, "start with the front matter: ---, question, author, lang, ---")
                continue
            if meta.get("question") != qid:
                error(path, f"question: must be {qid}")
            if (meta.get("author") or "").lower() != login.lower():
                error(path, f"author: must be your GitHub login, {login}")
            if meta.get("lang") != questions[qid].get("lang"):
                error(path, f"lang: must be {questions[qid].get('lang')}, the question's language")
            if meta.get("written-by-me") != "yes":
                error(path, "written-by-me: yes is required (see CONTRIBUTING.md)")
            if not MIN_ANSWER <= len(body) <= MAX_ANSWER:
                error(path, f"the answer is {len(body)} characters; between {MIN_ANSWER} and {MAX_ANSWER}")
            if len(errors) == before:
                answered.add(qid)
    return answered


def check_authors(login, files):
    for f in files:
        parts = f.split("/")
        if len(parts) == 3 and parts[0] == "answers" and os.path.exists(os.path.join(ROOT, f)):
            if parts[2][:-3].lower() != login.lower():
                error(os.path.join(ROOT, f), f"a pull request by {login} can only add or change answers/<id>/{login}.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--author")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    questions = load_questions()
    answered = check_answers(questions)
    if a.author:
        check_authors(a.author, a.files)
    if a.stats:
        print(f"{len(answered)} of {len(questions)} questions have at least one answer")
    for e in errors:
        print(e)
    if errors:
        sys.exit(1)
    print("ok")


if __name__ == "__main__":
    main()
