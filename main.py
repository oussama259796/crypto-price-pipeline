from project.extract import   fatche
from project.tronsform import tronsform
from project.load import load_crypto

def main():
    
    data = fatche()
    ruslta = tronsform(data)
    load_crypto(ruslta)



if __name__ == "__main__":
    main()
