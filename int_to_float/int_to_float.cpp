#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>

union Float_t
{
    Float_t(float num = 0.0f) : f(num) {}
    // Portable extraction of components.
    bool Negative() const { return (i >> 31) != 0; }
    int32_t RawMantissa() const { return i & ((1 << 23) - 1); }
    int32_t RawExponent() const { return (i >> 23) & 0xFF; }
 
    int32_t i;
    float f;
    struct
    {   // Bitfields for exploration. Do not use in production code.
        uint32_t mantissa : 23;
        uint32_t exponent : 8;
        uint32_t sign : 1;
    } parts;
};

void print_flag(){
    puts("Congrats! ;)");

    FILE *fp; 
    int c; 
    fp = fopen("/usr/share/flag.txt","r");

    // Read the output of the flag file    
    if(fp){
        while((c = getc(fp)) != EOF)
            putchar(c); 
        fclose(fp);

    }else {
          puts("Unable to read flag");
    }
}

int main(){
    
    float f; 
    
    printf("Float number: ");

    // Getting a float with the integer field
    scanf("%d", &f);

    // Convert type for debugging
    Float_t num(f);
    printf("Float: %1.8e, Integer number: 0x%08X, Sign: %d, Exponent: %d, Mantissa: 0x%06X\n",
        num.f, num.i,
        num.parts.sign, num.parts.exponent, num.parts.mantissa);

    if(f == -12.25){
        print_flag();
    }
}