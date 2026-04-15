import sounddevice as sd
import soundfile as sf
import numpy as np
duree = 10
#Mode mono
mono = 1
# frequence d'echantillonnage
f8000 = 8000
f44100 = 44100
def enregistrement(duree, mono, fs):
    print("Enregistrement en cours...")
    # rec prend en parametre le nombre de frame (nombre d'échantillonnage), 
    # la fréquence fs qui est par defaut à 44100 
    # Et le nombre de canaux channel (mono ou stéréo)
    audio = sd.rec(
        frames=int(duree * fs),
        samplerate = fs,
        channels = mono,
    )
    sd.wait()
    print("Enregistrement terminé.")
    return audio

def sauvegarde(audio, fs, nom_fichier):
    # Sauvegarde du fichier audio au format WAV en utilisant le format PCM 8 bits
    sf.write(nom_fichier + ".wav", audio, fs, subtype='PCM_U8')
    print(f"Fichier audio sauvegardé sous le nom : {nom_fichier}")


def main():
    print("="*50)
    print("Bienvenue dans le programme d'enregistrement audio !")
    print("="*50)

    print("Veuillez enregistrer votre audio 8kHz")
    audio_8Hz = enregistrement(duree, mono, f8000)
    sauvegarde(audio_8Hz, f8000, "enregistrement_8kHz")

    print("Veuillez enregistrer votre audio 44.1kHz")
    audio_44100 = enregistrement(duree, mono, f44100)
    sauvegarde(audio_44100, f44100, "enregistrement_44.1kHz")

if __name__ == "__main__":
    main()
