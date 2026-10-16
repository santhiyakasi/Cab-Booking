import copy
original=[[1,2],[3,4]]
shallow= copy.copy(original)
shallow[0][1]=10
shallow[1][1]=20
print(original)
print(shallow)

import copy
original =[[1,2],[3,4]]
deep= copy.deepcopy(original)
deep[0][1]=10
print(deep)
print(original)

