import math
import random
import socket
import sys
import time
from urllib.parse import parse_qs
import pyaudio
import numpy
import threading
import functools


tone = 2
g = 0
once = 0

print('-- Output frequency details --')
samplerate = 5000  #int(input('Input Hz: ')  )
duration = .2  # int(input('Duration (in seconds): '))
fc = 500  # int(input('Frequency carrier (500-1500): '))
fm = 5


#tRcryption


class AIlayer:
    def __init__(self):
        1

    @staticmethod
    def rtcheckaccuracy(func):
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            goatvar = 0
            for x in range(len(str(self.contents))):
                result = func(self, *args, **kwargs)
                if self.accurate/self.tis < .99:
                    accuy = self.accurate
                    differencen = accuy
                    self.final = self.final[:self.x] + "0" + self.final[self.x + 1:]
                    if accuy > differencen:
                        self.final = self.final[:self.x] + self.final[self.x + 1:]
                        self.final = self.final[:self.x] + "1" + self.final[self.x + 1:]
                if self.speculativeaccuracyscore < 10:
                    specacc = self.speculative
                    changein = specacc
                    self.final = self.final[:self.x] + "0" + self.final[self.x + 1:]
                    if specacc > changein:
                        self.final = self.final[:self.x] + self.final[self.x + 1:]
                        self.final = self.final[:self.x] + "1" + self.final[self.x + 1:]

                func(self, *args, **kwargs)

                return result

        return wrapper


def startotherclasses():
    global once
    if g == 1:
        Rd = Radio()
        Rd.rad(samplerate, duration, fc, fm)
        En = Encryption()
        En.runinit(tone, audio_data)  # rd input
        En.inputmath()
        En.decryptionl1()
        En.decryptyionl2(numofzs=En.nzpointz, numof1s=En.n1point1)
        feeding()
        if once == 1:
            Pr = Predictive()
            for a in range(5):
                Pr.readandappend()
                Pr.LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLl()
                Pr.predictivecreation()
                Pr.checkaccuracy()
                translation()




class Webconnect():
    def closer(self, client_socket):
        try:
            client_socket.shutdown(socket.SHUT_RDWR)
            return
        except OSError:
            1
        finally:
            client_socket.close()
            return

    def Webproj(self):
        global client_socket
        global server_socket
        global x
        global http_method
        global g
        global tone
        global once
        host = "0.0.0.0"
        port = 8000
        x = 0

        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen(10)

        print(f'Listening on port {port}')

        while True:
            client_socket, client_address = server_socket.accept()
            request = client_socket.recv(4096).decode(errors="replace")

            if not request:
                client_socket.close()
                continue

            head, _, req_body = request.partition("\r\n\r\n")
            post_data = parse_qs(req_body)

            http_method = head.split()[0]

            with open('bindex.html', encoding='utf-8') as f:
                content = f.read()

            page = content.encode('utf-8')
            response = ("HTTP/1.1 200 OK\r\n"
                        "Content-Type: text/html; charset=utf-8\r\n"
                        f"Content-Length: {len(page)}\r\n"
                        "Connection: close\r\n"
                        "\r\n").encode() + page

            client_socket.sendall(response)

            print(post_data)
            key = post_data.get('Key', [None])[0]
            startotherclasses()

            if key == '5':
                tone = 1
                g += 1
                once += 1
                self.closer(client_socket)
            if key == '10':  # killswitch
                sys.exit()


class Encryption:
    def runinit(self, tone, audiobin):
        while tone == 2:
            time.sleep(1)

        self.y = float(tone)  # input from rd
        self.i = 0
        self.variable = 0
        self.new = 0
        self.z = (audiobin)
        self.newz = []
        self.l1 = []
        self.l2 = []
        for x in range(1, len(self.z)):
            audionum = self.z[x]
            self.newz.append(audionum)

    def inputmath(self):
        print(self.z[self.i - 1])
        for x in range(1, len(self.newz)):
            if self.newz[x - 1] == 1.0:
                self.variable = float((self.variable)) - 1
                print('removed 1 from self.var')
                print(self.variable)
                self.l1.append(1)
                self.l2.append('a')

            if self.newz[x - 1] == 0.0:
                self.variable = float((self.variable)) - .01
                print('removed .01 from self.var')
                print(self.variable)
                self.l2.append(0)
                self.l1.append('b')

        if self.variable < 0:
            self.difference = float(0) - float(self.variable)
            print(self.difference)

            self.new = self.difference * (self.y * 2)

    # def morencryption(self):
    #     self.i += 1
    #
    #     if self.new > self.i * self.y:
    #         1
    #         self.new = self.new / 2
    #         print(self.new)
    #
    #     return self.new

    def decryptionl1(self):
        self.li = 0
        self.lqv = 0
        self.n1 = 0
        self.dif = len(self.newz) - self.new
        print(self.dif)

        for x in range(int(self.difference)):
            if self.lqv == 0:
                self.ndif = self.difference - .01
                self.li += 1
            if self.ndif == int:
                self.lqv += 1
            if self.lqv != 0:
                if self.ndif > 0:
                    self.ndif -= 1
                    self.n1 += 1
            numofzs = self.li
            numof1s = self.n1
            self.nzpointz = numofzs
            self.n1point1 = numof1s  ######### These are just concept layers, it's safer because you need to run through each part of the program first to get to the next part (I don't know if I'm explaining that well-but it sends numofzs and numof1s into the decryptionl2 instead of using self variables so there's a visible split between encryption & decryption, you can't run decryption algorithm without running the encryption algorithm first (does that make sense? idk)

    def decryptyionl2(self, numofzs, numof1s):
        1
        self.listofheaven = []
        self.l3 = self.l1 + self.l2
        if numofzs:
            for x in self.l3:
                if x == 'a':
                    self.listofheaven.append(1)
                elif x == 'b':
                    self.listofheaven.append(0)
                elif int(x) == 1:
                    self.listofheaven.append(1)
                elif int(x) == 0:
                    self.listofheaven.append(0)

        print(self.listofheaven)
        l = ''
        for x in range(len(self.listofheaven)):
            l += str(self.listofheaven[x])
        print(audiobin)
        print('\n')
        print(l)
        if audiobin == self.listofheaven:
            print('Decryption worked despite all the odds')

        # SOMETHING is wrong with this


class Radio:
    def __init__(self):
        1

    def rad(self, sample_rate, duration, f_carrier, f_mod):
        global audio_data
        global g
        g = 1

        timearray = numpy.linspace(0, duration, int(sample_rate * duration), endpoint=False)
        carrier = numpy.sin(2 * numpy.pi * f_carrier * timearray)
        modulator = 0.5 * (1 + numpy.sin(2 * numpy.pi * f_mod * timearray))
        waveform = carrier * modulator

        audio_data = waveform.astype(numpy.float32).tobytes()
        p = pyaudio.PyAudio()

        stream = p.open(format=pyaudio.paFloat32,
                        channels=1,
                        rate=sample_rate,
                        output=True)

        stream.write(audio_data)

        stream.stop_stream()
        stream.close()
        p.terminate()

        print(audio_data)
        global audiobin
        audiobin = bin(int.from_bytes(audio_data, byteorder='big'))[2:]
        print(audiobin)


class Predictive:
    def __init__(self):
        self.binlist = []
        self.it = 0
        self.xm = []
        self.ym = []
        self.lake = 0
        self.trackingvariablenum = 0
        self.numberofpairs = 0
        self.numberofnonpairs = 0
        self.pairbias = 0
        self.numberofones = 0
        self.numberofzeroes = 0
        self.onesbias = 0
        self.zeroesbias = 0
        self.pairofzeroesbias = 0
        self.pairofonesbias = 0
        self.biastozerofirstonesecond = 0
        self.biastoonefirstzerosecond = 0
        self.inlistpairs = 0
        self.shouldnthappen = 0
        self.nochange = 0
        self.final = ""
        self.accurate = 0
        self.tis = 0

    def readandappend(self):
        with open('databackup.txt', 'r') as f:
            self.contents = f.read()
            for x in range(len(self.contents)):
                binnumber = self.contents[x]
                self.binlist.append(binnumber)

    def LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLl(self):
        for entry in range(len(self.binlist)):
            self.trackingvariablenum += 1

            if len(self.binlist) - self.trackingvariablenum >= 2:

                if int(self.binlist[entry]) == int(self.binlist[entry + 1]):
                    a = int(self.binlist[entry])
                    b = int(self.binlist[entry + 1])
                    self.ym.append([a, b])
                    self.ym.append(["", ""])

                    if self.binlist[entry] == 1:
                        self.onesbias += 1
                    elif self.binlist[entry] == 0:
                        self.zeroesbias += 1
                    if self.binlist[entry + 1] == 1:
                        self.onesbias += 1
                    elif self.binlist[entry + 1] == 0:
                        self.zeroesbias += 1

                    if str(self.binlist[entry]) + str(self.binlist[entry + 1]) == "00":
                        self.pairofzeroesbias += 1
                    elif str(self.binlist[entry]) + str(self.binlist[entry + 1]) == "11":
                        self.pairofonesbias += 1

                    self.lake += 2
                    entry += 1
                    self.numberofpairs += 1


                else:
                    self.ym.append([int(self.binlist[entry]), int(self.binlist[entry + 1])])
                    self.xm.append(["", ""])

                    if self.binlist[entry] == 1:
                        self.onesbias += 1
                    elif self.binlist[entry] == 0:
                        self.zeroesbias += 1
                    if self.binlist[entry + 1] == 1:
                        self.onesbias += 1
                    elif self.binlist[entry + 1] == 0:
                        self.zeroesbias += 1

                    if str(self.binlist[entry]) + str(self.binlist[entry + 1]) == "01":
                        self.biastozerofirstonesecond += 1
                    elif str(self.binlist[entry]) + str(self.binlist[entry + 1]) == "10":
                        self.biastoonefirstzerosecond += 1

                    self.lake += 2
                    entry += 1
                    self.numberofnonpairs += 1
        #print(self.xm)
        #print(self.ym)

    def predictivecreation(self):
        for x in range(len(self.xm)):
            inlisthalfpairs = 0
            for y in range(2):
                self.predictivexvariable = self.xm[x][y]
                self.predictiveyvariable = self.ym[x][y]

                if self.predictivexvariable == self.predictiveyvariable:
                    inlisthalfpairs += 1

                if x - len(self.xm) >= 2:
                        self.predictiveyvariabletwo = self.xm[x][y + 1]
                        self.predictivexvariabletwo = self.ym[x][y + 1]

                        if self.xm[x][y + 1] == self.xm[x][y]:
                            self.pairbias += 1
                            if self.xm[x][y + 1] and self.xm[x][y] == [0, 0]:
                                self.numberofpairs += 1
                                self.pairofzeroesbias += 1
                            elif self.xm[x][y + 1] and self.xm[x][y] == [0, 1]:
                                self.numberofnonpairs += 1
                                self.biastozerofirstonesecond += 1
                            elif self.xm[x][y + 1] and self.xm[x][y] == [1, 0]:
                                self.numberofnonpairs += 1
                                self.biastoonefirstzerosecond += 1
                            elif self.xm[x][y + 1] and self.xm[x][y] == [1, 1]:
                                self.numberofpairs += 1
                                self.pairofonesbias += 1
                            elif self.xm[x][y + 1] and self.xm[x][y] == ["", ""]:
                                self.shouldnthappen += 1

                        elif self.xm[x][y + 1] != self.xm[x][y]:
                            self.pairbias -= 1
                            if self.xm[x][y + 1] == [0, 0]:
                                self.pairofzeroesbias += 1
                                self.numberofpairs += 1
                                if self.xm[x][y] == [0, 1]:
                                    self.zeroesbias += 1  # we increase zeroes bias here because the amount of zeroes is more than the amount of 1s in the 4 digits
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                elif self.xm[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.pairofonesbias += 1
                                elif self.xm[x][y] == [1, 0]:
                                    self.zeroesbias += 1
                                    self.biastoonefirstzerosecond += 1
                                    self.numberofnonpairs += 1
                                else:
                                    1

                            if self.xm[x][y + 1] == [0, 1]:
                                self.numberofnonpairs += 1
                                self.biastozerofirstonesecond += 1
                                if self.xm[x][y] == [1, 0]:
                                    self.biastoonefirstzerosecond += 1
                                    self.numberofnonpairs += 1
                                elif self.xm[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.onesbias += 1
                                    self.pairofonesbias += 1
                                elif self.xm[x][y] == [0, 0]:
                                    self.zeroesbias += 1
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                else:
                                    1

                            if self.xm[x][y + 1] == [1, 0]:
                                self.numberofnonpairs += 1
                                self.biastoonefirstzerosecond += 1
                                if self.xm[x][y] == [0, 1]:
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                elif self.xm[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.onesbias += 1
                                    self.pairofonesbias += 1
                                elif self.xm[x][y] == [0, 0]:
                                    self.zeroesbias += 1
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                else:
                                    1

                            if self.xm[x][y + 1] == [1, 1]:
                                self.numberofpairs += 1
                                self.pairofonesbias += 1
                                if self.xm[x][y] == [0, 1]:
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                    self.onesbias += 1
                                elif self.xm[x][y] == [1, 0]:
                                    self.numberofnonpairs += 1
                                    self.onesbias += 1
                                    self.biastoonefirstzerosecond += 1
                                elif self.xm[x][y] == [0, 0]:
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                else:
                                    1

                            if self.xm[x][y] == ["", ""]:
                                if self.xm[x][y] == [0, 1]:
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                elif self.xm[x][y] == [1, 0]:
                                    self.numberofnonpairs += 1
                                    self.biastoonefirstzerosecond += 1
                                elif self.xm[x][y] == [0, 0]:
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                elif self.xm[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.pairofonesbias += 1
                                self.xm.pop([x][y])

                        # math logic for deciding change in [][]
                        pairlogic = (self.numberofpairs + self.pairbias) - self.numberofnonpairs
                        if pairlogic == 0:
                            random.seed(self.pairbias)
                            rand = random.randint(1, 2)
                            if rand == 1:
                                pairlogic += 1
                            elif rand == 2:
                                pairlogic -= 1
                        if pairlogic > 0:
                            # pair
                            zeroespairmath = self.zeroesbias + self.pairofzeroesbias
                            onespairmath = self.onesbias + self.pairofonesbias
                            if onespairmath == zeroespairmath:
                                random.seed(self.pairbias + onespairmath + zeroespairmath)
                                randtwo = random.randint(1, 2)
                                if randtwo == 1:
                                    onespairmath += 1
                                if randtwo == 2:
                                    zeroespairmath += 1
                            if onespairmath > zeroespairmath:
                                self.xm[x][y] = [1, 1]
                            elif zeroespairmath > onespairmath:
                                self.xm[x][y] = [0, 0]

                        if 0 > pairlogic:
                            #not pair
                            zeroone = self.onesbias + self.biastozerofirstonesecond + self.zeroesbias
                            onezero = self.onesbias + self.biastoonefirstzerosecond + self.zeroesbias
                            random.seed(zeroone + onezero)
                            randthree = random.randint(1, 2)
                            if zeroone == onezero:
                                if randthree == 1:
                                    zeroone += 1
                                if randthree == 2:
                                    onezero += 1
                            if zeroone > onezero:
                                self.xm[x][y] = [0, 1]
                            elif onezero > zeroone:
                                self.xm[x][y] = [1, 0]

                        # THIS IS THE OTHER SET OF LOGIC FOR YM ( change to for loop soon if possible )
                        if self.ym[x][y + 1] == self.ym[x][y]:
                            self.pairbias += 1
                            if self.ym[x][y + 1] and self.ym[x][y] == [0, 0]:
                                self.numberofpairs += 1
                                self.pairofzeroesbias += 1
                            elif self.ym[x][y + 1] and self.ym[x][y] == [0, 1]:
                                self.numberofnonpairs += 1
                                self.biastozerofirstonesecond += 1
                            elif self.ym[x][y + 1] and self.ym[x][y] == [1, 0]:
                                self.numberofnonpairs += 1
                                self.biastoonefirstzerosecond += 1
                            elif self.ym[x][y + 1] and self.ym[x][y] == [1, 1]:
                                self.numberofpairs += 1
                                self.pairofonesbias += 1
                            elif self.ym[x][y + 1] and self.ym[x][y] == ["", ""]:
                                self.shouldnthappen += 1

                        elif self.ym[x][y + 1] != self.ym[x][y]:
                            self.pairbias -= 1
                            if self.ym[x][y + 1] == [0, 0]:
                                self.pairofzeroesbias += 1
                                self.numberofpairs += 1
                                if self.ym[x][y] == [0, 1]:
                                    self.zeroesbias += 1  # we increase zeroes bias here because the amount of zeroes is more than the amount of 1s in the 4 digits
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                elif self.ym[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.pairofonesbias += 1
                                elif self.ym[x][y] == [1, 0]:
                                    self.zeroesbias += 1
                                    self.biastoonefirstzerosecond += 1
                                    self.numberofnonpairs += 1
                                else:
                                    1

                            elif self.ym[x][y + 1] == [0, 1]:
                                self.numberofnonpairs += 1
                                self.biastozerofirstonesecond += 1
                                if self.ym[x][y] == [1, 0]:
                                    self.biastoonefirstzerosecond += 1
                                    self.numberofnonpairs += 1
                                elif self.ym[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.onesbias += 1
                                    self.pairofonesbias += 1
                                elif self.ym[x][y] == [0, 0]:
                                    self.zeroesbias += 1
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                else:
                                    1

                            elif self.ym[x][y + 1] == [1, 0]:
                                self.numberofnonpairs += 1
                                self.biastoonefirstzerosecond += 1
                                if self.ym[x][y] == [0, 1]:
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                elif self.ym[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.onesbias += 1
                                    self.pairofonesbias += 1
                                elif self.ym[x][y] == [0, 0]:
                                    self.zeroesbias += 1
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                else:
                                    1

                            elif self.ym[x][y + 1] == [1, 1]:
                                self.numberofpairs += 1
                                self.pairofonesbias += 1
                                if self.ym[x][y] == [0, 1]:
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                    self.onesbias += 1
                                elif self.ym[x][y] == [1, 0]:
                                    self.numberofnonpairs += 1
                                    self.onesbias += 1
                                    self.biastoonefirstzerosecond += 1
                                elif self.ym[x][y] == [0, 0]:
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                else:
                                    1

                            elif self.ym[x][y] == ["", ""]:
                                if self.ym[x][y] == [0, 1]:
                                    self.biastozerofirstonesecond += 1
                                    self.numberofnonpairs += 1
                                elif self.ym[x][y] == [1, 0]:
                                    self.numberofnonpairs += 1
                                    self.biastoonefirstzerosecond += 1
                                elif self.ym[x][y] == [0, 0]:
                                    self.pairofzeroesbias += 1
                                    self.numberofpairs += 1
                                if self.ym[x][y] == [1, 1]:
                                    self.numberofpairs += 1
                                    self.pairofonesbias += 1
                                self.ym.pop([x][y])

                        # math logic for deciding change in [][]
                        pairlogic = (self.numberofpairs + self.pairbias) - self.numberofnonpairs
                        if pairlogic == 0:
                            random.seed(self.pairbias)
                            rand = random.randint(1, 2)
                            if rand == 1:
                                pairlogic += 1
                            elif rand == 2:
                                pairlogic -= 1
                        if pairlogic > 0:
                            # pair
                            zeroespairmath = self.zeroesbias + self.pairofzeroesbias
                            onespairmath = self.onesbias + self.pairofonesbias
                            if onespairmath == zeroespairmath:
                                random.seed(self.pairbias + onespairmath + zeroespairmath)
                                randtwo = random.randint(1, 2)
                                if randtwo == 1:
                                    onespairmath += 1
                                elif randtwo == 2:
                                    zeroespairmath += 1
                            if onespairmath > zeroespairmath:
                                self.ym[x][y] = [1, 1]
                            elif zeroespairmath > onespairmath:
                                self.ym[x][y] = [0, 0]

                        if 0 > pairlogic:
                            #not pair
                            zeroone = self.onesbias + self.biastozerofirstonesecond + self.zeroesbias
                            onezero = self.onesbias + self.biastoonefirstzerosecond + self.zeroesbias
                            random.seed(zeroone + onezero)
                            randthree = random.randint(1, 2)
                            if zeroone == onezero:
                                if randthree == 1:
                                    zeroone += 1
                                elif randthree == 2:
                                    onezero += 1
                            if zeroone > onezero:
                                self.ym[x][y] = [0, 1]
                            elif onezero > zeroone:
                                self.ym[x][y] = [1, 0]

            self.newbinary = self.ym + self.xm

    def f1nal(self):
        print(len(self.newbinary))
        for x in range(len(self.newbinary)):
            print(x)
            for y in range(2):
                if self.newbinary[x][y] == 1:
                    self.final = self.final + "1"
                elif self.newbinary[x][y] == 0:
                    self.final = self.final + "0"

        print('final')
        with open(f"databackupnew.txt", 'w') as f:
            f.write(self.contents)
        with open(f"databackup.txt", 'w') as f:
            f.write(self.final)#[:-4] for 20k hertz


    1

    # global accurate
    # global speculative
    # global speculativeaccuracyscore
    # global final
    # global x

    @AIlayer.rtcheckaccuracy
    def checkaccuracy(self):
        1


        self.otherrunvar = 0
        self.x = 0
        self.n = self.x
        self.speculative = 0

        for x in range(len(str(self.contents))):
            if self.final[x] == self.contents[x]:
                self.accurate += 1
                self.otherrunvar += 2

            if self.final[self.otherrunvar] == self.contents[self.n]:
                self.accurate += 1
                self.n -= 1
                self.speculative += 1

            self.tis += 1.75  #( 1 to 2 )
            accu = self.accurate / self.tis

        print(self.accurate)
        print(self.tis)
        print('% Accuracy: ', self.accurate / self.tis)
        print('Confidence Variable: ', (self.accurate / self.tis) / (
                    self.speculative / self.tis))  # something like this for confidence var.. look @ z score
        self.speculativeaccuracyscore = (self.accurate / self.tis) / ( self.speculative / self.tis)
        # if self.speculativeaccuracyscore < 30:
        #     # log some data here, try and see what went wrong
        #     sys.exit()


def feeding():
    1
    # data feeding to both the backup save files & the active
    with open('databackup.txt', 'w') as f:
        f.write(audiobin)

    


def translation():
    with open(f"b1n.txt", 'r') as holybinarymog:
        print('opened')
        holybinary = holybinarymog.read()
        bytearrayobjectcreation = int(holybinary, 2).to_bytes(len(holybinary) // 8, byteorder='big')
    p = pyaudio.PyAudio()

    stream = p.open(format=pyaudio.paInt16, channels=1, rate=samplerate, output=True)

    stream.write(bytearrayobjectcreation)

    stream.stop_stream()
    stream.close()
    p.terminate()


Wb = Webconnect()
Wb.Webproj()

#  Basic idea
# Encryption/Decryption method with a kill switch based on input in the localhost site as well as integration with radio signalling

