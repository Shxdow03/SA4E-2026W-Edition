from Pipeline import Pipeline
from Services import TranslationService
import argparse
import sys

def main():
    try:
        parser = argparse.ArgumentParser(
            prog='Main',
            description='Run service'
        )
        parser.add_argument('-e', '--experiment', required=False, default=False, action="store_true", help="Run Experiment")
        parser.add_argument('-s', '--service', required=False, default=False, action="store_true", help="Run Service")
        args = parser.parse_args()

        if len(sys.argv) == 1:
            print(parser.format_help())
            sys.exit(0)

        if args.experiment:
            Pipeline.experiment()

        if args.service:
            TranslationService.run_service()

    except KeyboardInterrupt:
        print("Finished with Keyboard Interrupt.", flush=True)
        sys.exit(1)


if __name__ == '__main__':
    main()