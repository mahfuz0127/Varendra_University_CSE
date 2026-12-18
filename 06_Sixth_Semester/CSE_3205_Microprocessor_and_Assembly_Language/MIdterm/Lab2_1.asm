.model small
.stack 100h

.data 
a db 'Hi. I am Mahfuz. $' ;veriable declaration $ sign string er sesh bojhai.
.code

main proc
    
    mov ax,@data    ;Loads the base address of the .data segment into the general accumulator register AX.
    mov ds,ax       ;move the .data address ax to ds, 8086 is not store data address directly to the ds so ax is medium or bridge.
    
    mov ah,9        ;9 is the command of output a string
    lea dx,a        ;load effective address, loads the offset memory address os string a into register.
    int 21h
    
    exit:
    mov ah,4ch
    int 21h
    main endp
end main

