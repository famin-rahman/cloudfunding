from web3 import Web3,HTTPProvider
blockchain_address="http://127.0.0.1:7545"
web3=Web3(HTTPProvider(blockchain_address))
if web3.isConnected():


    acc1="0x7B2c17827c10E4A4e88074d94e3D11A5c61C3e3d"
    acc2="0x5B664Ce3E9322BC1868ef8305021d0320F2B6Da9"

    prvkey="0x5804eab08860b789f861cca66358a93eada1d060b080d60ebd657ea2625993d3"
    nonce= web3.eth.getTransactionCount(acc1)

    abcd = web3.eth.get_balance(acc1)
    abcd=web3.fromWei(abcd,'ether')
    print(abcd)



    tx={
        'nonce':nonce,
        'to':acc2,
        'value':web3.toWei(1,'ether'),
        'gas':200000,
        'gasPrice':web3.toWei('50','gwei')
    }
    signedtx=web3.eth.account.sign_transaction(tx,prvkey)
    hashx=web3.eth.send_raw_transaction(signedtx.rawTransaction)
    print(web3.toHex(hashx))