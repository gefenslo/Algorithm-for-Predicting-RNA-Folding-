import numpy as np

def is_pairable(B1,B2):
  if (B1=='A' and B2=='U') or (B2=='A' and B1=='U'):
    return True
  elif (B1=='G' and B2=='C') or (B2=='G' and B1=='C'):
    return True
  return False


def calc_Matrixes(matrixM,matrixK,length,seq):
  for cross_num in range(length):
    i=0
    while(i+cross_num<length):
      j=i+cross_num
      max_k,max_val=-1,matrixM[i][j-1]
      for k in range(i,j):
        if(is_pairable(seq[k],seq[j])):
          val=matrixM[i][k-1]+matrixM[k+1][j-1]+1
          if(val>max_val):
            max_k=k
            max_val=val
      matrixM[i][j]=max_val
      matrixK[i][j]=int(max_k)
      i+=1
  return matrixM,matrixK

      
       
  
def traceback(i,j,matrixK):
  if i>=j:
    return []
  if matrixK[i][j]==-1:
    return traceback(i,j-1,matrixK)
  else:
    k=matrixK[i][j]
    return [(k+1,j+1)]+traceback(i,k-1,matrixK)+traceback(k+1,j-1,matrixK)
  
  
def main():
  seq = input("Please enter your RNA seq: ")
  seqLength=len(seq)
  
  matrixM=np.zeros((seqLength, seqLength), dtype=int)
  matrixK=np.zeros((seqLength, seqLength), dtype=int)
  
  matrixM,matrixK=calc_Matrixes(matrixM,matrixK,seqLength,seq)

  # print_matrix(matrixM, "M (max base pairs)")
  # print_matrix(matrixK, "K (traceback, -1 means unpaired)")
  pairs=traceback(0,seqLength-1,matrixK)
  
  print("\nBase pairs:")
  for a, b in pairs:
    print(f"({int(a)}, {int(b)})")



if __name__=="__main__":
    main()