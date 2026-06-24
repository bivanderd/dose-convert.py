print("Mau hitung Dosis Total (d) atau Volume Obat (v)?")
pilihan = input("d/v? ")

if pilihan == "d":
    berat =  float ( input ("masukan berat badan (kg)= "))
    dosis =  float ( input ("masukkan Dosis obat (mg/kg)= "))
    total_dosis = berat * dosis 
    print ("ini hasil dosis total (mg)=",total_dosis)  

if pilihan == "v":
    pilihan_2 = input ("apakah sudah tau dosis totalnya [y/n]= ")
    if pilihan_2 == "y":
        dosis2 = float( input("Berapa Dosis totalnya(mg)= "))
        Kekuatan = float( input ("Berapa kekuataan sediaan(mg)= " ))
        volume = float (input ("berapakah volume sediaan (mL)= "))
        vol_obat = (dosis2 / Kekuatan) * volume
        print ("ini hasil Volume Obat (mL)= ",vol_obat)

    if pilihan_2 == "n":
        print("Silahkan isi data di bawah untuk mencari dosis total")
        berat =  float ( input ("masukan berat badan (kg)= "))
        dosis =  float ( input ("masukkan Dosis obat (mg/kg)= "))
        total_dosis = berat * dosis 
        print ("ini hasil dosis total (mg)=",total_dosis) 
        print ("----------------------------------------")
        print ("Lanjut hitung Volume obat")
        dosis2 = float( input("Berapa Dosis totalnya(mg)= "))
        Kekuatan = float( input ("Berapa kekuataan sediaan(mg)= " ))
        volume = float (input ("berapakah volume sediaan (mL)= "))
        vol_obat = (dosis2 / Kekuatan) * volume
        print ("ini hasil Volume Obat (mL)= ",vol_obat)

