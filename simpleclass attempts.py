class saving_account:
    def __init__(self, acc_no, owner, balance):
        self.acc_no = acc_no
        self.owner = owner
        self.balance = balance

   
members = {
    "10013" : ("john" , 10000),
    "10014" : ("peter" , 30000)
}    
member_accounts = []


for acc_no, (owner, balance) in members.items():
    member_accounts.append(saving_account(acc_no, owner, balance))
    print(member_accounts)
for acc in member_accounts:
    print(f"Account No: {acc.acc_no}, Owner: {acc.owner}, Balance: {acc.balance}")    

