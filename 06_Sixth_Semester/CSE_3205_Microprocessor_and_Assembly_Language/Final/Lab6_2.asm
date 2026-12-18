.model small
.stack 100h

.data
num db 08h
even_msg db 'The number is even. $'
odd_msg db 'The number is odd. $'
.code
main proc
    mov ax,@data
    mov ds,ax
    
    mov al,num
    and al,01h
    jz if_even
    
    mov ah,9
    lea dx,odd_msg
    int 21h
    jmp exit
    
    if_even:
    mov ah,9
    lea dx,even_msg
    int 21h
    
    exit:
    mov ah,4ch
    int 21h
    main endp
end main