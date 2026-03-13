def write_output(metrics):
    """Generates and writes the HR report."""
    print("HR Report:")
    for key, value in metrics.items():
        print(f"{key}: {value}")
    print("Report generated successfully.")