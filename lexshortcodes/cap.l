%{
#include<stdio.h>
#include<ctype.h>

int newword = 1;
%}

%%
[a-zA-Z] {
    if(newword)
    {
        putchar(toupper(yytext[0]));
        newword = 0;
    }
    else
    {
        putchar(yytext[0]);
    }
}

[ \t\n] {
    putchar(yytext[0]);
    newword = 1;
}

. {
    putchar(yytext[0]);
}
%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter a string:\n");
    yylex();
    return 0;
}