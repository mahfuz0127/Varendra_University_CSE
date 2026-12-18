.MODEL SMALL
.STACK 100H 
.CODE

MAIN PROC
    MOV AL,3
    MOV BL,2
    MUL BL 
    
    MOV AH,2
    MOV DL,AL
    ADD DL,48
    INT 21H
    
    EXIT:
    MOV AH,4CH               
    INT 21H 
    MAIN ENDP
END MAIN
      