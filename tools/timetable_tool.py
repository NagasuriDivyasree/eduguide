def build_schedule(subjects, days, hours_per_day=2):
    if not subjects:
        subjects = ['General']
    output = []
    idx = 0
    for d in range(1, days+1):
        subj = subjects[idx % len(subjects)]
        output.append(f"Day {d}: {subj} — {hours_per_day} hour(s) (suggested topics: basics, practice, summary)")
        idx += 1
    return "Study Plan:\n" + "\n".join(output)
