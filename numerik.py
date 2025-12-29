k = 0.1
T_ruangan = 25
h = 1   #Langkah waktu
T = 80  # suhu awal

# Waktu simulasi (0 sampai 3 detik)
waktu = 3

print("t\tSuhu (Derajat C)")
print(0,"\t", T)

#Metode Euler
for t in range(1, waktu + 1):
    dTdt = -k * (T - T_ruangan)
    T = T + h * dTdt
    print(t, "\t", round(T, 3))