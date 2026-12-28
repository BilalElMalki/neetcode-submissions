class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        validRows = self.verifyRows(board)
        validCols = self.verifyColumns(board)
        valid3By3Grid = self.verify3By3Grid(board)

        return validRows and validCols and valid3By3Grid

    def verifyRows(self, board: List[List[str]]) -> bool:
        
        for i in range(len(board)):
            candidates = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
            for j in range(len(board[0])):
                if(board[i][j] == "."):
                    continue
                else:
                    if(board[i][j] in candidates):
                        candidates.remove(board[i][j])
                    else:
                        return False    
        return True                



    def verifyColumns(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            candidates = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
            for j in range(len(board[0])):
                if(board[j][i] == "."):
                    continue
                else:
                    if(board[j][i] in candidates):
                        candidates.remove(board[j][i])
                    else:
                        return False    
        return True

    def verify3By3Grid(self, board: List[List[str]]) -> bool:
        return self.oneGrid3By3(board,0,3,0,3) and self.oneGrid3By3(board,0,3,3,6) and self.oneGrid3By3(board,0,3,6,9) and self.oneGrid3By3(board,3,6,0,3) and self.oneGrid3By3(board,3,6,3,6) and self.oneGrid3By3(board,3,6,6,9) and self.oneGrid3By3(board,6,9,0,3) and self.oneGrid3By3(board,6,9,3,6) and self.oneGrid3By3(board,6,9,6,9)        

    def oneGrid3By3(self, board: List[List[str]], postionRowI, positionColI,postionRowJ, positionColJ) -> bool:
        candidates = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
        for i in range(postionRowI,positionColI):
            for j in range(postionRowJ,positionColJ):
                if(board[i][j] == "."):
                    continue
                else:
                    if(board[i][j] in candidates):
                        candidates.remove(board[i][j])
                    else:
                        return False
        return True                    