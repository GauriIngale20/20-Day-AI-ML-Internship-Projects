from src.evaluator import run_baseline_evaluation
from src.threshold_analyzer import analyze_thresholds
from src.error_analyzer import analyze_errors


def main():
    print("=" * 55)
    print("DAY 15: DETECTION EVALUATION AND THRESHOLDING")
    print("=" * 55)

    print("\n[1/3] Running baseline evaluation...")
    run_baseline_evaluation()

    print("\n[2/3] Comparing confidence thresholds...")
    analyze_thresholds()

    print("\n[3/3] Analyzing detection errors...")
    analyze_errors()

    print("\nDay-15 evaluation completed.")


if __name__ == "__main__":
    main()
