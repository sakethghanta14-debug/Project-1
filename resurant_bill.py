def total_calc(bill_amout,tip_perc):
    #define function to calculate the tip on bill
   total = bill_amout*(1+0.01*tip_perc)
   total = round(total,2)
   print(f"Please pay ${total}")

   #specify only bill_amout
   #default value of tip percentage is used
   
total_calc(150,20)
