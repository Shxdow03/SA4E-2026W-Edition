export PYTHONPATH="$PYTHONPATH:$HOME/PycharmProjects/SA4E-2026W-Edition/src"
export PYTHONBUFFERED=1
python3 -m Data.FileDataGenerator -l de -i Exp -t "Das schmeckt." -p Data/Input/ -f example_file.json
#python3 -m Data.ZeroMQDataGenerator -l de -t "Das schmeckt richtig gut." -u "tcp://127.0.0.1:5570" -f example_zeromq.json