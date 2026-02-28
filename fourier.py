import numpy as np
from numpy import zeros
from cmath import exp, pi
import matplotlib.pyplot as plt

#PART 1 Waveform for piano
def waveform1(audio1):
        #set x, y coordinates
        data=np.loadtxt(audio1)
        sample_rate=44100
        time=np.linspace(0,len(data)/sample_rate,num=len(data))
        
        #set up plot
        plt.figure()
        plt.plot(time,data)
        plt.ylabel('Amplitude')
        plt.title ('Waveform of Piano')
        plt.savefig('piano_waveform.png')
        return data

#PART 2 Waveform for trumpet
def waveform2(audio2):
        #set x, y coordinates
        data=np.loadtxt(audio2)
        sample_rate=44100
        time=np.linspace(0,len(data)/sample_rate,num=len(data))
        
        #set up plot
        plt.figure()
        plt.plot(time,data)
        plt.ylabel('Amplitude')
        plt.title ('Waveform of Trumpet')
        plt.savefig('trumpet_waveform.png')
        return data

def Fourier(y) :

    N=len(y)
    c=zeros(N//2+1, complex)
    for k in range(N//2+1):
        for n in range(N):
            c[k]+=y[n]*exp(-2j*pi*k*n/N)

    plt.figure()
    plt.plot(np.abs(c))
    plt.xlabel('Time in seconds')
    plt.ylabel('Amplitude')  
    plt.title ('Fourier')

    print("fourier working")
    plt.savefig('myfourierplot.png')
    plt.show()

#EXECUTION OF ALL

audio1='piano.txt'
audio2='trumpet.txt'

piano_data=waveform1(audio1)
trumpet_data=waveform2(audio2)
