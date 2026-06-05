%{
#include <stdio.h>
%}
%%
[0-9]+[02468]   { printf("Even\n"); }
[0-9]+[13579]   { printf("Odd\n"); }
[ \t\n]         ;
.               { printf("Invalid\n"); }
%%
int main(){ yylex(); return 0; }
int yywrap(){ return 1; }