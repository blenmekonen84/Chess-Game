from cmu_graphics import *

#if you press the key C it should take you to game over

def onAppStart(app):
    app.wChessPieces = [['wP'] * 8,
                        ['wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR']]
    app.bChessPieces= [['bP'] * 8,
                        ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR']]
    app.gameOver= False
    app.screen= 'start'
    app.turn='white'
    app.rows = 8
    app.cols = 8
    app.boardLeft = 50
    app.boardTop = 100
    app.boardWidth= 400
    app.boardHeight= 400
    app.selected = None
    app.message=''
    resetBoard(app)

def resetBoard(app):
    app.board= [[None for _ in range(8)] for _ in range(8)]
    app.turn = 'white'
    app.gameOver= False
    app.selected= None
    for col in range(8):
        app.board[0][col] = app.bChessPieces[1][col]
        app.board[1][col]= app.bChessPieces[0][col]
    for col in range(8):
        app.board[6][col] = app.wChessPieces[0][col]
        app.board[7][col] = app.wChessPieces[1][col]
        
def onKeyPress(app, key):
    if key == 'r':
        resetBoard(app)
        app.screen = 'start'
        return
    if app.screen == 'game':
        if key == 'g':
            app.gameOver= True
            app.message = 'Game Over Triggered!'
def onMousePress(app, mouseX, mouseY):
    if app.gameOver:
        return
    
    if app.screen == 'start':
        if 150 <=  mouseX <= 350 and 420 <= mouseY <= 480:
            app.screen = 'game'
            app.message=''
        return
    if app.screen== 'game':
        app.message= ''
        cellWidth, cellHeight = getCellSize(app)
        col = int((mouseX- app.boardLeft)// cellWidth)
        row = int((mouseY-app.boardTop)//cellHeight)
        if app.turn == 'white':
            if 0 <= row <8 and 0 <= col <8:
                selected = app.board[row][col]
                if app.selected == (row, col):
                    app.selected =None
                    return 
                
                
                if app.selected is None:
                    if selected is not None and getPieceColor(app, selected) == 'white':
                        app.selected = (row, col)
                else:
                    startRow, startCol = app.selected
                    # clicking on own piece again you have to change target
                    if selected is not None and getPieceColor(app, selected) == 'white':
                        app.selected = (row, col)
                    elif isLegalMove(app, startRow, startCol, row, col):
                        app.board[row][col] = app.board[startRow][startCol]
                        app.board[startRow][startCol] = None
                        app.selected = None
                        app.turn = 'black'
                        checkGameStatus(app)
                        if not app.gameOver:
                            makeBotMove(app)
                            checkGameStatus(app)
                    else:
                        app.message = "Oops! That's an illegal move!!"
                        app.selected= None
                    # if app.turn == 'white':
                    #     app.turn='black'
                    # else:
                    #     app.turn = 'white'
            
def getPieceColor(app, selected):
    if selected is None:
        return None
    if isinstance(selected, str) and selected.startswith('w'):
        return 'white'
    if isinstance(selected, str) and selected.startswith('b'):
        return 'black'
    return None
def redrawAll(app):
    if app.screen == 'start':
        drawStartScreen(app)
    if app.screen == 'game':
        drawGameScreen(app)
        
def drawStartScreen(app):
    drawRect(0,0, 500, 600, fill='seashell')
    drawLabel('Play Chess!', 250, 100, size=44, font='cursive', fill='hotPink', bold=True)
    drawRect(50, 180, 400,200, fill='white', border='lightPink', borderWidth=2,opacity=80)
    drawLabel('How To Play:', 250, 210, size=20, bold=True, fill= 'hotPink')
    drawLabel('1. You Play as the white chess pieces.', 250,260,size=16, fill='gray')
    drawLabel('2. Click a piece to select it (it will turn hot pink).', 250, 290, size=16, fill='gray')
    drawLabel('3. Take turns battling against the bot!', 250, 320, size=16,fill='gray')
    drawLabel('4. To restart press r or press g to end game!', 250, 350, size= 16, fill= 'gray')
    
    drawRect(150, 420, 200, 60, fill='lightPink', border='hotPink', borderWidth=1, align='left-top')
    drawLabel('Start Game!', 250, 450, size=18, bold=True, fill='white')

def drawGameScreen(app):
    drawRect(0,0, 500,600, fill='seashell')
    if app.gameOver:
        status= 'Game Over'
        bannerColor = 'darkRed'
    if app.turn == 'white':
        status = 'Your Turn'
        bannerColor= 'hotPink'
    else:
        status= "Bot's Turn"
        bannerColor= 'dimGray'
    drawRect(0,0, 500, 100, fill='seashell')
    drawLabel(status, 250, 50, size=24, bold=True, fill=bannerColor)
    if app.message != '':
        drawLabel(app.message, 250, 80, size=14, bold=True, fill='red')
        
    drawBoard(app)
    drawPieces(app)
    
def drawBoard(app):
    for row in range(app.rows):
        for col in range(app.cols):
            cellLeft, cellTop = getCellLeftTop(app, row, col)
            cellWidth, cellHeight = getCellSize(app)
            
            if (row + col) % 2 == 0:
                color= 'seashell'
            else:
                color = 'lightPink'
            if app.selected == (row, col):
                color = 'hotPink'
            drawRect(cellLeft, cellTop, cellWidth, cellHeight, fill= color, border='black', borderWidth=1)
    if app.selected is not None:
        startRow, startCol = app.selected
        if app.board[startRow][startCol] is not None:
            cellWidth, cellHeight= getCellSize(app)
            for r in range(8):
                for c in range(8):
                    if isLegalMove(app, startRow, startCol, r, c):
                        cX= app.boardLeft + c * cellWidth + cellWidth/2
                        cY = app.boardTop + r * cellHeight + cellHeight / 2
                    
                        if app.board[r][c] is not None:
                            drawCircle(cX, cY, cellWidth/2, fill = None, border= 'blue', borderWidth= 4, opacity= 70)
                        else:
                            drawCircle(cX, cY, cellWidth/6, fill = 'blue', opacity= 60)
def drawPieces(app):
    cellWidth, cellHeight= getCellSize(app)
    for row in range(8):
        for col in range(8):
            piece= app.board[row][col]
            if piece is not None:
                cellLeft, cellTop= getCellLeftTop(app, row, col)
                image_path = f'images/{piece}.png'
                drawImage(image_path, cellLeft + cellWidth/2, cellTop + cellHeight/2, width=cellWidth-6, height=cellHeight-6, align='center')

def getCellLeftTop(app, row, col):
    cellWidth, cellHeight = getCellSize(app)
    cellLeft= app.boardLeft + col*cellWidth
    cellTop= app.boardTop + row * cellHeight
    return (cellLeft, cellTop)

def getCellSize(app):
    cellWidth= app.boardWidth/app.cols
    cellHeight = app.boardHeight/app.rows
    return (cellWidth, cellHeight)
#Game logistics thus far

def getPieceType(app, image):
    if image is None:
        return None
    piece_char = image[1] if len(image) > 1 else ''
    piece_map = {'P': 'pawn', 'N': 'knight', 'B': 'bishop', 'R': 'rook', 'Q': 'queen', 'K': 'king'}
    return piece_map.get(piece_char, None)
    
    
def isLegalMove(app, startRow, startCol, endRow, endCol):
    piece= app.board[startRow][startCol]
    if piece is None:
        return False
    target= app.board[endRow][endCol]
    
    pieceType = getPieceType(app, piece)
    pieceColor= getPieceColor(app, piece)
    targetColor= getPieceColor(app, target)
    if pieceColor == targetColor:
        return False
    
    rowDiff= endRow- startRow
    colDiff= endCol-startCol
    # pawn rules
    if pieceType =='pawn':
        if pieceColor =='white':
            if colDiff == 0 and target is None:
                if rowDiff== -1:
                    return True
                if startRow == 6 and rowDiff == -2 and app.board[5][startCol] is None:
                    return True
            if abs(colDiff) == 1 and rowDiff == -1 and targetColor=='black':
                    return True
        else:
            if colDiff == 0 and target is None:
                if rowDiff== 1:
                    return True
                if startRow == 1 and rowDiff ==2 and app.board[2][startCol] is None:
                    return True
            if abs(colDiff)==1 and rowDiff == 1 and targetColor =='white':
                return True
    elif pieceType == 'rook':
        if rowDiff == 0 or colDiff==0:
            return isPathClear(app, startRow, startCol, endRow, endCol)
    elif pieceType =='bishop':
        if abs(rowDiff)== abs(colDiff):
            return isPathClear(app,startRow, startCol, endRow, endCol)
    elif pieceType=='queen':
        if rowDiff==0 or colDiff==0 or abs(rowDiff)== abs(colDiff):
            return isPathClear(app, startRow, startCol, endRow, endCol)
    elif pieceType == 'knight':
        if (abs(rowDiff) == 2 and abs(colDiff)==1) or (abs(rowDiff)==1 and abs(colDiff)==2):
            return True
    elif pieceType == 'king':
        if abs(rowDiff) <= 1 and abs(colDiff)<= 1:
            return True
    
    return False

def isPathClear(app, startRow, startCol, endRow, endCol):
    rowStep=0 if endRow==startRow else (1 if endRow > startRow else -1)
    colStep=0 if endCol==startCol else (1 if endCol > startCol else -1)
    
    currRow, currCol= startRow + rowStep, startCol+colStep
    while (currRow, currCol) != (endRow, endCol):
        if app.board[currRow][currCol] is not None:
            return False
        currRow += rowStep
        currCol += colStep
    return True

#bot
def makeBotMove(app):
    #trying to get the bot to look two moves ahead
    if app.gameOver:
        return
    bestScore, bestMove = minimax(app, 2, True, -99999, 99999)
    
    if bestMove is not None:
        startR, startC, endR, endC = bestMove
        app.board[endR][endC]= app.board[startR][startC]
        app.board[startR][startC] = None
    app.turn = 'white'

def minimax(app, depth, isMaximizing, alpha, beta):
    if depth == 0:
        return evaluateBoard(app), None
    bestMove= None
    if isMaximizing:
        bestScore = -99999
        blackPieces= [(r,c) for r in range(8) for c in range(8) if getPieceColor(app,app.board[r][c]) == 'black']
        for r, c in blackPieces:
            for targetRow in range(8):
                for targetCol in range(8):
                    if isLegalMove(app, r, c, targetRow,targetCol):
                        ogTarget = app.board[targetRow][targetCol]
                        ogStart = app.board[r][c]
                        app.board[targetRow][targetCol] = ogStart
                        app.board[r][c] = None
                                
                        score, temp = minimax(app, depth-1, False, alpha, beta)
                                
                        app.board[r][c] = ogStart
                        app.board[targetRow][targetCol] = ogTarget
                                
                        if score > bestScore:
                            bestScore = score
                            bestMove = (r, c, targetRow, targetCol)
                        alpha= max(alpha, bestScore)
                        if beta <= alpha:
                            break
        return bestScore, bestMove
    else:
        bestScore = 99999
        whitePieces = [(r,c) for r in range(8) for c in range(8) if getPieceColor(app, app.board[r][c])=='white']
        for r, c in whitePieces:
            for targetRow in range(8):
                for targetCol in range(8):
                    if isLegalMove(app, r, c, targetRow, targetCol):
                        ogTarget = app.board[targetRow][targetCol]
                        ogStart = app.board[r][c]
                        app.board[targetRow][targetCol] = ogStart
                        app.board[r][c] = None
                                
                        score, temp = minimax(app, depth-1, True, alpha, beta)
                                
                        app.board[r][c] = ogStart
                        app.board[targetRow][targetCol] = ogTarget
                                
                        if score < bestScore:
                            bestScore =score
                            bestMove= (r, c, targetRow, targetCol)
                            
                        beta= min(beta, bestScore)
                        if beta <= alpha:
                            break
        return bestScore, bestMove
        


def evaluateBoard(app):
    score= 0
    pieceValues = {'pawn': 10, 'knight': 30, 'bishop':30, 'rook':50, 'queen':90, 'king': 900}
    for r in range(8):
        for c in range(8):
            piece= app.board[r][c]
            if piece is not None:
                p = getPieceType(app, piece)
                color = getPieceColor(app, piece)
                val= pieceValues.get(p, 0)
                if color =='black':
                    score += val
                else:
                    score -= val
    return score
    
#How do we checkif it is a checkmate and game is over!

def findKing(app, color):
    for r in range(8):
        for c in range(8):
            piece = app.board[r][c]
            if piece is not None and getPieceColor(app, piece)== color:
                if getPieceType(app, piece) == 'king':
                    return(r, c)
    return None

def isKingInCheck(app, color):
    kingPosition = findKing(app, color)
    if kingPosition is None:
        return False
    kRow, kCol = kingPosition
    enemyColor = 'black' if color == 'white' else 'white'
    
    for r in range(8):
        for c in range(8):
            piece = app.board[r][c]
            if piece is not None and getPieceColor(app, piece) == enemyColor:
                if isLegalMove(app, r, c, kRow, kCol):
                    return True
    return False
    
def hasAnyLegalMoves(app, color):
    for r in range(8):
        for c in range(8):
            piece = app.board[r][c]
            if piece is not None and getPieceColor(app, piece)==color:
                for targetRow in range(8):
                    for targetCol in range(8):
                        if isLegalMove(app, r, c, targetRow, targetCol):
                            ogTarget = app.board[targetRow][targetCol]
                            ogStart = app.board[r][c]
                            app.board[targetRow][targetCol] = ogStart
                            app.board[r][c] = None
                            inCheck = isKingInCheck(app, color) 
                            app.board[r][c] = ogStart
                            app.board[targetRow][targetCol] = ogTarget
                            if not inCheck:
                                return True
    return False
    
def checkGameStatus(app):
    currentPlayer = app.turn
    if not hasAnyLegalMoves(app, currentPlayer):
        app.gameOver = True
        if isKingInCheck(app,currentPlayer):
            winner=  'Bot' if currentPlayer == 'white' else 'Player'
            app.message = f'Checkmate! {winner} wins!'
        else:
            app.message = 'Stalemate! Game is a draw.'
    
    
def main():
    runApp(width=500, height=600)

main()
