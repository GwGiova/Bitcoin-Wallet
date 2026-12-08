import hashlib
import hmac
from coincurve import PrivateKey

SECP256K1_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def GenerateMasterPrivateKeyAndMasterChainCode(MnemonicSeed_Str):

    #I Inserted this constant variable to that if one day the BIP39 standard may change, the developers
    #Can change the value of it, instead of directly writing the value in the function
    KEY_STR = "Bitcoin seed"

    HashOfSeedAndKey_Str = hmac.new(KEY_STR.encode(), bytes.fromhex(MnemonicSeed_Str), hashlib.sha512).digest().hex()

    #The master private key as defined in the BIP32 standard, is the first 32 byte of the seed's + key resulting hash
    MasterPrivateKey_Str = HashOfSeedAndKey_Str[0:64]     #First 32 byte
    #The master chain code as defined in the BIP32 standard, is the last 32 byte of the seed's + key resulting hash
    MasterChainCode_Str = HashOfSeedAndKey_Str[64:128]    #Last 32 byte

    return MasterPrivateKey_Str, MasterChainCode_Str

def GenerateChildKeys(IsItHardened_Bool, ParentChainCode_Int, ParentPrivateKey_Int, ParentPublicKey_Int, Index_Int):

    ParentChainCode_Bytes = ParentChainCode_Int.to_bytes(32, "big")
    ParentPublicKey_Bytes = ParentPublicKey_Int.to_bytes(33, "big")
    ParentPrivateKey_Bytes = ParentPrivateKey_Int.to_bytes(32, "big")
    Index_Bytes = Index_Int.to_bytes(4, "big")

    if(IsItHardened_Bool == False):

        I = hmac.new(ParentChainCode_Bytes, ParentPublicKey_Bytes + Index_Bytes, hashlib.sha512).digest().hex()

        ChildChainCodeHexFormat_Str = I[64:]

        ChildChainCode_Int = int(ChildChainCodeHexFormat_Str, 16)

        ILowInHexFormat_Str = I[:64]

        ILow_Int = int(ILowInHexFormat_Str, 16)

        Sum = ParentPrivateKey_Int + ILow_Int

        Secp256k1Modulus_Int = int(SECP256K1_ORDER, 16)

        ChildPrivateKey_Int = Sum % Secp256k1Modulus_Int
        ChildPrivateKey_Bytes = ChildPrivateKey_Int.to_bytes(32, "big")

        PrivateKey_Coincurve = PrivateKey(ChildPrivateKey_Bytes)

        PublicKey_Coincurve = PrivateKey_Coincurve.public_key

        ChildPublicKeyXCoordinates_Int, ChildPublicKeyYCoordinates_Int = PublicKey_Coincurve.point()

        ChildPublicKeyXCoordinates_Bytes = ChildPublicKeyXCoordinates_Int.to_bytes(32, "big")

        ChildPublicKeyYCoordinates_Bytes = ChildPublicKeyYCoordinates_Int.to_bytes(32, "big")

        #04 is the prefix for the uncompressed public key
        ChildPublicKeyUncompressed_Bytes = b'\x04' + ChildPublicKeyXCoordinates_Bytes + ChildPublicKeyYCoordinates_Bytes

        ChildPublicKeyUncompressedHexFormat_Str = hex(int.from_bytes(ChildPublicKeyUncompressed_Bytes, "big")).zfill(65)

        return ChildChainCode_Int, ChildPrivateKey_Int, ChildPublicKeyUncompressedHexFormat_Str, ChildPublicKeyUncompressed_Bytes