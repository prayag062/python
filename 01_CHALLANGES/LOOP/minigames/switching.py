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
y=0

for i in range(0,20+1):
    if(y%2==0):
        x=fn[array_num]
        fn[array_num]=ln[array_num]
        ln[array_num]=x

        array_num+=1
        y=y+1

    else:
        y=y+1
        x=ln[array_num]
        ln[array_num]=fn[array_num]
        fn[array_num]=x


print(f"first names: {fn}")
print("\n")
print(f"last names: {ln}")
        

    

    