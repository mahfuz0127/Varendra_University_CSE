.model small
.stack 100h

.data
show db 'Enter the charecter y or Y: $'
disp db 13, 10, '*VU_CSE* $'
other db 13 , 10, 'The input charecter in not y or Y. $'

.code
main proc
    mov ax,@data
    mov ds,ax
    
    mov ah,9
    lea dx,show
    int 21h
    
    mov ah,1
    int 21h
    mov bl,al
    
    cmp bl,'y'
    je display
    
    cmp bl,"Y"
    je display
    
    mov ah,9
    lea dx,other
    int 21h
    
    jmp exit
    
    display:
    mov ah,9
    lea dx,disp
    int 21h
    
    exit:
    mov ah,4ch
    int 21h
    main endp
end main
