def build_report(log_entries):
    report_text = ''
    for entry in log_entries:
        # MAUVAISE PRATIQUE : L'utilisation de += dans une boucle pour des strings
        # provoque de multiples réallocations mémoire très coûteuses en CPU/RAM.
        report_text += f"Log: {entry}\n"
        
    return report_text
