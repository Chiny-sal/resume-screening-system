import os
import pandas as pd
from extract_text import load_all_resumes, extract_text_from_txt
from preprocess import preprocess
from skill_extraction import SKILLS_DB, build_matcher, extract_skills
from similarity_scoring import rank_resumes

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    resumes_folder = os.path.join(base_dir, "../data/resumes")
    jd_path = os.path.join(base_dir, "../data/job_description.txt")
    output_folder = os.path.join(base_dir, "../output")

    raw_resumes = load_all_resumes(resumes_folder)
    raw_jd = extract_text_from_txt(jd_path)

    clean_resumes = {f: preprocess(t) for f, t in raw_resumes.items()}
    clean_jd = preprocess(raw_jd)

    ranked = rank_resumes(clean_jd, clean_resumes)

    matcher = build_matcher(SKILLS_DB)
    jd_skills = extract_skills(raw_jd, matcher)

    results = []
    for filename, score in ranked:
        resume_skills = extract_skills(raw_resumes[filename], matcher)
        matched = jd_skills & resume_skills
        missing = jd_skills - resume_skills
        results.append({
            "candidate": filename,
            "match_score_%": round(score * 100, 2),
            "matched_skills": ", ".join(sorted(matched)),
            "missing_skills": ", ".join(sorted(missing)),
        })

    df = pd.DataFrame(results)
    os.makedirs(output_folder, exist_ok=True)
    csv_path = os.path.join(output_folder, "ranked_candidates.csv")
    df.to_csv(csv_path, index=False)
    
    print("\n--- Candidate Ranking Results ---")
    print(df.to_string(index=False))
    print(f"\nSaved output to {csv_path}")

if __name__ == "__main__":
    main()