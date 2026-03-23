import math


def main():
    secret = "my_secret"
    challenge = "random_challenge"


    proof = zero_knowledge_proof(secret, challenge)
    print("Proof generated:", proof)

    is_valid = verify_proof(proof, challenge, secret)
    print("Proof verification result:", is_valid)



def zero_knowledge_proof(secret, challenge):
    proof = hash((secret, challenge))
    return proof

def verify_proof(proof, challenge, secret):
    return proof == hash((secret, challenge))



def test_zero_knowledge_proof():
    secret = "test_secret"
    challenge = "test_challenge"
    proof = zero_knowledge_proof(secret, challenge)
    assert verify_proof(proof, challenge, secret) == True
    assert verify_proof(proof, challenge, "wrong_secret") == False
    assert verify_proof(proof, "wrong_challenge", secret) == False

main()