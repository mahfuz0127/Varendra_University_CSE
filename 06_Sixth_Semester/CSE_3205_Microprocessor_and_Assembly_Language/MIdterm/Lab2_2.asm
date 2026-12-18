.model small
.stack 100h
.code

main proc
;input into bl
    mov ah,1
    int 21h
    mov bl,al
    
;input into bh
    mov ah,1
    int 21h  
    mov bh,al
    
;subtract bl-bh
    sub bl,bh
    add bl,48

;addition
    ;add bl,bh
    ;sub bl,48

;new line
    mov ah,2
    mov dl,10
    int 21h
    mov dl,13
    int 21h

;output
    mov ah,2
    mov dl,bl
    int 21h
    
    main endp
end main


