#atm system - nested if questions
pin='1234'
initial=15000
atm=6000
userpin=input('enter your pin')
if userpin==pin:
    print('pin verfied successfully')
    print('1.deposit')
    print('2.withdraw')
    print('3.balance enquiry')
    choice=input('enter your choice')
    if choice=='deposit':
        deposit=int(input('enter your amount'))
        if deposit > 0:
            initial += deposit
            atm += deposit
            print('deposit successful')
            print('initial balance:',initial)
        else:
            print('invalid deposit amount')
    elif choice=='withdraw':
        withdraw=int(input('enter your withdraw amount'))
        if withdraw > 10000:
            print('limit exceeded')
        elif withdraw %100 !=0:
            print('enter amount in multiples of 100')
        elif withdraw > initial -500:
            print('minimum balance 500 must be maintained')
        elif withdraw > atm:
            print('atm cash not sufficient')
        else:
            initial-=withdraw
            atm-=withdraw
            print('withdraw successfully')
            print('updated balance',initial)
            print('updated atm cash',atm)
    elif choice == 'balance enquiry':
        print('available balance',initial)
    else:
        print('invalid choice')
else:
    print('incorrect pin')
