import BIP39
import BIP32

EntropyChosenByTheUser_Int = int(input("Insert the entropy you want to chose (128/256 bit): "))

while EntropyChosenByTheUser_Int != 128 and EntropyChosenByTheUser_Int != 256:

    EntropyChosenByTheUser_Int = int(input("Insert the entropy you want to chose (128/256 bit): "))

#Number Generated in its formats
NumberWithEntropyChosen_Int, NumberWithEntropyChosenBitRepresentation_Str = BIP39.GeneratingNumberWithEntropy(EntropyChosenByTheUser_Int)

#Checksum in its formats
Checksum_Int, ChecksumBinFormat_Str = BIP39.CalculatingTheChecksum(NumberWithEntropyChosen_Int, EntropyChosenByTheUser_Int)

#Number Generated + Checksum in its formats
NumberPlusChecksumInBinaryFormat_Str = NumberWithEntropyChosenBitRepresentation_Str + ChecksumBinFormat_Str
NumberPlusChecksum_Int = int(NumberPlusChecksumInBinaryFormat_Str, 2)

BIP39_MnemonicWordsList = BIP39.GeneratingMnemonicWords(NumberPlusChecksumInBinaryFormat_Str)

BIP39_MasterSeed_Str, BIP39Password_Str = BIP39.GeneratingMnemonicWordsSeed(BIP39_MnemonicWordsList)

#BIP39 Implementation Finishes Here