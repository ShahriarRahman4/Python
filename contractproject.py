contact ={}

def Showfunction():
    print(contact.items())
    print("Name \t Contract")
    for key in contact:
        print("{} \t {}".format(key,contact.get(key)))

while True:
    choice = input("1.Add new contract \n"
                   "2.Search the contract\n"
                   "3.Display the contract\n"
                   "4.Edit the contract\n"
                   "5.Delete the contract\n"
                   "6.Exit\n"
                   "Enter : ")
    if choice == "1":
        name  = input("Add Your Contract Name : ")
        phone = input("Add Your Phone Number :  ")
        contact[name]=phone
    elif choice == "2":
        contractname=input("Search The Contract: ")
        if contractname in contact:
            print(contractname,"Contract number is : ",contact[contractname])
        else:
            print("Not found the contract")

    elif choice == "3" :
        if not contact:
            print("contact book is empty")
        else:
            Showfunction()

    elif choice == "4":
        editContract = input("Enter your contract :")
        if editContract in contact:
            phone = input("Change Your Number : ")
            contact[editContract] = phone
            print("Contract Updated Successfully")
            Showfunction()
        else:
            print("Name is not found in the contract book")

    elif choice =="5" :
        del_contact= input("Which contract you want to delete? :")
        if del_contact in contact:
            deletedconfirm=input("Do you want to delete this contract y/n")
            if deletedconfirm == "y" or deletedconfirm == "Y":
                contact.pop(del_contact)
                Showfunction()
        else:
            print("The name is not found in the contract book")

    else:
        break






