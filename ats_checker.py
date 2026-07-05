def ats_score(resume,job):
    
    resume_words=set(resume.lower().split())
    job_words=set(job.lower().split())

    match=resume_words.intersection(job_words)

    if len(job_words)==0:
        return 0

    score=(len(match)/len(job_words))*100

    return round(score,2)