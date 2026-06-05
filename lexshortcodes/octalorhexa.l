%{
#include <stdio.h>
%}

%%
0[0-7]+                 { printf("Octal Number: %s\n", yytext); }

0[xX][0-9a-fA-F]+       { printf("Hexadecimal Number: %s\n", yytext); }

[ \t\n]+                ;

.                       { printf("Invalid: %s\n", yytext); }
%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter numbers:\n");
    yylex();
    return 0;
}