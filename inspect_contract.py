from web3 import Web3, HTTPProvider
import json

path = r'C:\Users\Lenovo\Desktop\Crowdfunding\crwdbc\build\contracts\Crowdfunding.json'
with open(path) as f:
    contract_json = json.load(f)

abi = contract_json['abi']
web3 = Web3(HTTPProvider('http://127.0.0.1:7545'))
contract = web3.eth.contract(address='0x1D2A8311028022fb7EfF95163d34ca954622E3b5', abi=abi)
print('connected', web3.is_connected())
print('block', web3.eth.block_number)
start = max(web3.eth.block_number - 10, 0)
for i in range(web3.eth.block_number, start, -1):
    block = web3.eth.get_block(i, full_transactions=True)
    print('block', i, 'txs', len(block.transactions))
    for tx in block.transactions:
        if tx['to'] and tx['to'].lower() == contract.address.lower():
            print('  contract tx', tx['hash'].hex())
            try:
                func, args = contract.decode_function_input(tx['input'])
                print('    func', func.fn_name, args)
            except Exception as e:
                print('    decode failed', e)
