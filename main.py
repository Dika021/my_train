from pydoc import text
import sys
import time



def typ(tex:str, deley:float = 0.05):
    for ch in tex:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(deley)
    print()

typ('hi its_ali......')
typ('hi iamali and whoareyou -- ..')
