# from Vinsloev Academy's "Build a Port Scanner"
# https://www.youtube.com/watch?v=bH-3PuQC_n0

from socket import *

def conScan(tgtHost, tgtPort):
    try:
        connskt = socket(AF_INET, SOCK_STREAM) # sockets are the endpoint 4 communication between programs over a network!
        #af_inet configures the socket to work with ipv4 addresses
        # sock_stream specifies socket type as a stream socket
        # ^streams are connection-oriented sequenced flows of data .
        
        connskt.connect((tgtHost, tgtPort))
        print('[+]%d/tcp open'% tgtPort) #modulo-style string interpolation (c), could revise with f-strings
        #multiple var could be specified with '%s and %d' %(var1, var2)
        connskt.close()
    except:
        print('[-]%d/tcp closed'% tgtPort)
    
def portScan(tgtHost, tgtPorts):
    try:
        tgtIp = gethostbyname(tgtHost)
    except:
        print('[-] Cannot resolve %s '% tgtHost)
        return
    try:
        tgtName = gethostbyaddr(tgtIp)
        print('\n[+] Scan result of: %s '% tgtName[0])
    except:
        print('\n[+] Scan result of: %s '% tgtIp)
    setdefaulttimeout(1)
    for tgtPort in tgtPorts:
        print('Scanning port: %d'% tgtPort)
        conScan(tgtHost, int(tgtPort))



if __name__ == '__main__':
    portScan('google.com', [80, 22])
    
    
    
### External Notes, Learning 

# socket is a resource in the underlying OS . multiple processes can have a handle
# (file descriptor for interaction w/ socket) to the same kernel-level socket.

# closing socket.close() socket decrements the handle count (for processes using it)
# by one, if that handle count reaches 0 the socket is deallocated