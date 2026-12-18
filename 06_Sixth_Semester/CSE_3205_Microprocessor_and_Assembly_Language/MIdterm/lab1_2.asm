.model small
.stack 100h
.code

main proc
    mov ah,1    ;ah is assigned for input and 1 is a command for user input and store the value in al
    int 21h     ;read kye into al
    mov bl,al   ;bacup al into bl

    mov ah,2    ;ah is also input and 2 is a cammand for output --this is a output sassion
    mov dl,10   ;because of dl resister is output, it output the ascii 10 (LF-Line Feed) that is add a new line.
    int 21h
    mov dl,13   ;(dl-output) and it show the cursor to the left (ascii 13 (CR) - carrige return)
    int 21h

    mov ah,2    ;ah is also input and 2 is a cammand for output --this is a output sassion
    mov dl,bl   ;move value of bl into dl, dl is assigned for output
    int 21h

    exit:
    mov ah,4ch  ;return 0
    int 21h
    main endp

end main
