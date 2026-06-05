%{
#include<stdio.h>
%}

%%
[0-9]+              { printf("Integer Number\n"); }

[0-9]+"."[0-9]+     { printf("Real Number\n"); }

\n                  { return 0; }

.                   { printf("Invalid Input\n"); }
%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter a number: ");
    yylex();
    return 0;
}