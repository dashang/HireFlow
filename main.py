"""HireFlow - Simple Candidate Search Engine"""

import os
from core.ingestion import load_resumes, load_job_descriptions, load_pdf
from core.vector_store import VectorStore

def search_candidates(jd_text: str, top_k: int = 5):
    vs = VectorStore()
    if not vs.initialize():
        print("❌ Failed to initialize vector store")
        return []
    
    if not vs.is_ready():
        print("❌ Vector store not ready")
        return []
    
    results = vs.search_resumes(jd_text, top_k=top_k)
    return results

def main():
    """Simple candidate search interface"""
    print("🚀 HireFlow - Candidate Search Engine")
    
    # Vector store will be initialized when needed
    print("✅ Vector store ready for initialization")
    
    resume_dir, jd_dir = "data/resumes", "data/jds"
    if not all(os.path.exists(d) for d in [resume_dir, jd_dir]):
        print("❌ Data directories not found")
        return
    
    print("📚 Loading existing documents...")
    resumes = load_resumes(resume_dir)
    jds = load_job_descriptions(jd_dir)
    print(f"✅ Loaded {len(resumes)} resumes and {len(jds)} job descriptions")
    
    while True:
        print("\n1. Search Candidates 2. Exit")
        choice = input("Choice: ").strip()
        
        if choice == "1":
            print("🔍 Search candidates for a job...")
            jd_files = [f for f in os.listdir(jd_dir) if f.endswith('.pdf')]
            
            if not jd_files:
                print("❌ No job descriptions found")
                continue
            
            for i, f in enumerate(jd_files, 1):
                jd_name = f.replace('.pdf', '').replace('_', ' ').title()
                print(f"   {i}. {jd_name}")
            
            try:
                idx = int(input(f"Select (1-{len(jd_files)}): ")) - 1
                if 0 <= idx < len(jd_files):
                    jd_path = os.path.join(jd_dir, jd_files[idx])
                    
                    jd_text = load_pdf(jd_path)
                    if not jd_text:
                        print("❌ Failed to load job description")
                        continue
                    
                    candidates = search_candidates(jd_text, top_k=5)
                    
                    if candidates:
                        print(f"\n✅ Found {len(candidates)} candidates:")
                        for i, c in enumerate(candidates[:5], 1):
                            name = c.get('name', 'Unknown')
                            candidate_id = c.get('candidate_id', '')
                            score = c.get('score', 0)
                            print(f"   {i}. {name} (ID: {candidate_id}, Score: {score:.3f})")
                    else:
                        print("❌ No candidates found")
                else:
                    print("❌ Invalid selection")
            except (ValueError, IndexError):
                print("❌ Invalid input")
                
        elif choice == "2":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()
