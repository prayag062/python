fn = [
  "Sharma",
  "Pratima",
  "Adhikari",
  "Samiksha",
  "Thapa",
  "Aastha",
  "Rai",
  "Rojina",
  "Koirala",
  "Kritika",
  "Basnet",
  "Sushmita",
  "Khadka",
  "Prakriti",
  "Gautam",
  "Alisha",
  "Oli",
  "Sneha",
  "Regmi",
  "Nirmala"
];

ln = [
  "Aarav",
  "Karki",
  "Sujan",
  "Poudel",
  "Nischal",
  "Gurung",
  "Bibek",
  "Shrestha",
  "Sagar",
  "Tamang",
  "Anish",
  "Magar",
  "Roshan",
  "Bhandari",
  "Niraj",
  "Acharya",
  "Utsav",
  "Limbu",
  "Aayush",
  "Maharjan"
];

array_num=0
y=1

for i in range(1,20+1):
    if(y%i==0):
        x=fn[i]
        fn[i]=ln[i]
        ln[i]=x

        i+=1
        y=y+1

    else:
        y=y+1
        x=ln[i]
        ln[i]=fn[i]
        fn[i]=x


print(f"first names: {fn}")
print("\n")
print(f"last names: {ln}")
        

    

    