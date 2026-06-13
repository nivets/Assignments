from services.report import ReportGenerator

def main():
    report = ReportGenerator()
    report.generate_report(10, 5)

if __name__ == "__main__":
    main()