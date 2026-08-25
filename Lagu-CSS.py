import time
import sys

lyrics = [
    ("\nAku butuh perhatian",0.2),( "tapi tak kau hiraukan", 0.2),
    ("Aku butuh kasih sayang",0.2),("tapi tak kau berikan", 0.20),
    ("Aku mau di manja-manja ",0.2),("manja-manja", 0.10),
    ("Tapi kamu cuek-cuek aja", 0.10),
    ("Aku bete sama kamu", 0.17),
    ("Aku sebel sama kamu", 0.10),
    ("Aku keki sama kamu", 0.14),
    ("Aku bete bete bete", 0.12),
    ("Aku bete dicuekin", 0.14),
    ("Aku sebel dibiarin",0.15),
    ("Aku keki dianggurin",0.13),
    ("Aku bete bete bete",0.12),
    ("Ahhh beeteeeeeeeeeeeee",0.20),
]


delays = [4.5, 4.5, 4.5, 5.0, 3.0, 1.5, 6.6,2.0,1.5,1.5,2.0,2.0, 2.0,1.5,2.0]

def animate_text(text, char_delay):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(char_delay)
    sys.stdout.write('\n')
    sys.stdout.flush()

def main():
    for i, (text, char_delay) in enumerate(lyrics):
        animate_text(text, char_delay)
        if i < len(lyrics) - 1:
            next_line_delay = max(0, delays[i] - len(text) * char_delay)
            time.sleep(next_line_delay)

if __name__ == "__main__":
    main()

print('+==========================+')
print('+                          +')
print('+       KELOMPOK CSS       +')
print('+         MP2S_TI          +')
print('+                          +')
print('+         Chilla           +')
print('+         Ary              +')
print('+                          +')
print('+         Erlangga         +')
print('+         Bayu             +')
print('+         Yasin            +')
print('+         Irfan            +')
print('+         Hanna            +')
print('+         Shiva            +')
print('+         Zahra            +')
print('+                          +')
print('+==========================+')


#Gitinit,Gitstatus,Gitadd,Gitstatus,Gitcommit,Gitmain,Gitpush,
