#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Avaliação da Qualidade do Atendimento usando Lógica Fuzzy
Baseado no código do readme.md

Funcionalidades:
- Sistema fuzzy funcional com 5 regras de inferência
- Funções de pertinência triangulares e trapezoidais implementadas
- Método de defuzzificação por média ponderada
- Visualizações das funções de pertinência e superfície de qualidade
"""

import numpy as np
import matplotlib.pyplot as plt

# Configurar gráficos
plt.style.use('default')
plt.rcParams['figure.figsize'] = (15, 5)
plt.rcParams['font.size'] = 10

class SistemaFuzzyAtendimento:
    """Sistema de avaliação fuzzy para qualidade do atendimento"""
    
    def __init__(self):
        """Inicializa o sistema fuzzy"""
        self.setup_matplotlib()
    
    def setup_matplotlib(self):
        """Configurações do matplotlib"""
        plt.style.use('default')
        plt.rcParams['figure.facecolor'] = 'white'
        plt.rcParams['axes.grid'] = True
    
    # ==================== FUNÇÕES DE PERTINÊNCIA PARA TEMPO ====================
    
    def tempo_rapido(self, x):
        """Função de pertinência trapezoidal para tempo rápido (0-20 min)"""
        if x <= 10:
            return 1.0
        elif x <= 20:
            return (20 - x) / 10
        else:
            return 0.0
    
    def tempo_medio(self, x):
        """Função de pertinência triangular para tempo médio (10-30 min)"""
        if x <= 10:
            return 0.0
        elif x <= 20:
            return (x - 10) / 10
        elif x <= 30:
            return (30 - x) / 10
        else:
            return 0.0
    
    def tempo_lento(self, x):
        """Função de pertinência trapezoidal para tempo lento (25-60 min)"""
        if x <= 25:
            return 0.0
        elif x <= 35:
            return (x - 25) / 10
        else:
            return 1.0
    
    # ==================== FUNÇÕES DE PERTINÊNCIA PARA CORDIALIDADE ====================
    
    def cordialidade_baixa(self, x):
        """Função de pertinência trapezoidal para cordialidade baixa (0-5)"""
        if x <= 3:
            return 1.0
        elif x <= 5:
            return (5 - x) / 2
        else:
            return 0.0
    
    def cordialidade_media(self, x):
        """Função de pertinência triangular para cordialidade média (3-7)"""
        if x <= 3:
            return 0.0
        elif x <= 5:
            return (x - 3) / 2
        elif x <= 7:
            return (7 - x) / 2
        else:
            return 0.0
    
    def cordialidade_alta(self, x):
        """Função de pertinência trapezoidal para cordialidade alta (6-10)"""
        if x <= 6:
            return 0.0
        elif x <= 8:
            return (x - 6) / 2
        else:
            return 1.0
    
    # ==================== SISTEMA DE INFERÊNCIA FUZZY ====================
    
    def avaliar_atendimento(self, tempo, cordialidade):
        """
        Avalia a qualidade do atendimento usando 5 regras fuzzy
        
        Regras:
        1. Se tempo é rápido E cordialidade é alta → Qualidade EXCELENTE
        2. Se tempo é rápido E cordialidade é média → Qualidade BOA
        3. Se tempo é médio E cordialidade é alta → Qualidade BOA
        4. Se tempo é médio E cordialidade é média → Qualidade REGULAR
        5. Caso contrário → Qualidade RUIM
        
        Args:
            tempo (float): Tempo de espera em minutos (0-60)
            cordialidade (float): Cordialidade do atendente (0-10)
            
        Returns:
            dict: Dicionário com graus de pertinência e qualidade final
        """
        # Calcular graus de pertinência para tempo
        t_rapido = self.tempo_rapido(tempo)
        t_medio = self.tempo_medio(tempo)
        t_lento = self.tempo_lento(tempo)
        
        # Calcular graus de pertinência para cordialidade
        c_baixa = self.cordialidade_baixa(cordialidade)
        c_media = self.cordialidade_media(cordialidade)
        c_alta = self.cordialidade_alta(cordialidade)
        
        # Aplicar regras de inferência (usando operador MIN para E e MAX para OU)
        excelente = min(t_rapido, c_alta)  # Regra 1
        boa = max(min(t_rapido, c_media), min(t_medio, c_alta))  # Regras 2 e 3
        regular = min(t_medio, c_media)  # Regra 4
        ruim = max(min(t_lento, c_baixa), min(t_lento, c_media), min(t_lento, c_alta),
                   min(t_rapido, c_baixa), min(t_medio, c_baixa))  # Regra 5
        
        # Defuzzificação por média ponderada
        pesos = {'excelente': 9.0, 'boa': 7.0, 'regular': 5.0, 'ruim': 2.0}
        numerador = (excelente * pesos['excelente'] + 
                    boa * pesos['boa'] + 
                    regular * pesos['regular'] + 
                    ruim * pesos['ruim'])
        denominador = max(excelente + boa + regular + ruim, 0.001)
        qualidade_final = numerador / denominador
        
        return {
            'excelente': excelente,
            'boa': boa,
            'regular': regular,
            'ruim': ruim,
            'qualidade_final': qualidade_final,
            'pertinencias_tempo': {
                'rapido': t_rapido,
                'medio': t_medio,
                'lento': t_lento
            },
            'pertinencias_cordialidade': {
                'baixa': c_baixa,
                'media': c_media,
                'alta': c_alta
            }
        }
    
    # ==================== FUNÇÃO DE TESTE ====================
    
    def testar_sistema(self):
        """Testa o sistema com casos predefinidos"""
        casos_teste = [
            {"tempo": 8, "cordialidade": 9, "descricao": "Atendimento rápido e muito cordial"},
            {"tempo": 15, "cordialidade": 6, "descricao": "Atendimento médio"},
            {"tempo": 35, "cordialidade": 3, "descricao": "Atendimento demorado e pouco cordial"},
            {"tempo": 12, "cordialidade": 8, "descricao": "Bom atendimento geral"}
        ]
        
        print("=" * 60)
        print("TESTE DO SISTEMA DE LÓGICA FUZZY - QUALIDADE DO ATENDIMENTO")
        print("=" * 60)
        
        for i, caso in enumerate(casos_teste, 1):
            resultado = self.avaliar_atendimento(caso["tempo"], caso["cordialidade"])
            
            print(f"\nCaso {i}: {caso['descricao']}")
            print(f"  Tempo de espera: {caso['tempo']} minutos")
            print(f"  Cordialidade: {caso['cordialidade']}/10")
            print(f"  Graus de pertinência:")
            print(f"    Excelente: {resultado['excelente']:.3f}")
            print(f"    Boa:       {resultado['boa']:.3f}")
            print(f"    Regular:   {resultado['regular']:.3f}")
            print(f"    Ruim:      {resultado['ruim']:.3f}")
            print(f"  Qualidade final: {resultado['qualidade_final']:.2f}/10")
            
            # Classificação textual
            nota = resultado['qualidade_final']
            if nota >= 8.5:
                classificacao = "EXCELENTE 🌟"
            elif nota >= 7.0:
                classificacao = "BOM 👍"
            elif nota >= 5.0:
                classificacao = "REGULAR 😐"
            else:
                classificacao = "RUIM 👎"
            
            print(f"  Classificação: {classificacao}")
            print("-" * 50)
    
    # ==================== VISUALIZAÇÕES ====================
    
    def plotar_funcoes_pertinencia(self):
        """Plota as funções de pertinência e superfície de qualidade"""
        fig = plt.figure(figsize=(18, 6))
        
        # Subplot 1: Funções de pertinência para Tempo
        plt.subplot(1, 3, 1)
        tempo_range = np.linspace(0, 60, 200)
        
        plt.plot(tempo_range, [self.tempo_rapido(t) for t in tempo_range], 
                'g-', label='Rápido', linewidth=2.5)
        plt.plot(tempo_range, [self.tempo_medio(t) for t in tempo_range], 
                'y-', label='Médio', linewidth=2.5)
        plt.plot(tempo_range, [self.tempo_lento(t) for t in tempo_range], 
                'r-', label='Lento', linewidth=2.5)
        
        plt.title('Funções de Pertinência - Tempo de Espera', fontsize=12, fontweight='bold')
        plt.xlabel('Tempo (minutos)')
        plt.ylabel('Grau de Pertinência')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xlim(0, 60)
        plt.ylim(0, 1.1)
        
        # Subplot 2: Funções de pertinência para Cordialidade
        plt.subplot(1, 3, 2)
        cord_range = np.linspace(0, 10, 200)
        
        plt.plot(cord_range, [self.cordialidade_baixa(c) for c in cord_range], 
                'r-', label='Baixa', linewidth=2.5)
        plt.plot(cord_range, [self.cordialidade_media(c) for c in cord_range], 
                'y-', label='Média', linewidth=2.5)
        plt.plot(cord_range, [self.cordialidade_alta(c) for c in cord_range], 
                'g-', label='Alta', linewidth=2.5)
        
        plt.title('Funções de Pertinência - Cordialidade', fontsize=12, fontweight='bold')
        plt.xlabel('Cordialidade (0-10)')
        plt.ylabel('Grau de Pertinência')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xlim(0, 10)
        plt.ylim(0, 1.1)
        
        # Subplot 3: Superfície de qualidade
        plt.subplot(1, 3, 3)
        T, C = np.meshgrid(np.linspace(0, 60, 40), np.linspace(0, 10, 40))
        Z = np.zeros_like(T)
        
        for i in range(T.shape[0]):
            for j in range(T.shape[1]):
                resultado = self.avaliar_atendimento(T[i,j], C[i,j])
                Z[i,j] = resultado['qualidade_final']
        
        contour = plt.contourf(T, C, Z, levels=20, cmap='RdYlGn', alpha=0.8)
        plt.colorbar(contour, label='Qualidade (0-10)')
        
        # Adicionar linhas de contorno
        contour_lines = plt.contour(T, C, Z, levels=10, colors='black', alpha=0.4, linewidths=0.5)
        plt.clabel(contour_lines, inline=True, fontsize=8)
        
        plt.title('Superfície de Qualidade do Atendimento', fontsize=12, fontweight='bold')
        plt.xlabel('Tempo de Espera (min)')
        plt.ylabel('Cordialidade (0-10)')
        
        plt.tight_layout()
        plt.savefig('sistema_fuzzy_visualizacao.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("\n📊 Visualização salva como 'sistema_fuzzy_visualizacao.png'")

def main():
    """Função principal"""
    print("🤖 Sistema de Avaliação Fuzzy da Qualidade do Atendimento")
    print("=" * 60)
    
    # Criar instância do sistema
    sistema = SistemaFuzzyAtendimento()
    
    # Executar testes
    sistema.testar_sistema()
    
    # Gerar visualizações
    print("\n📈 Gerando visualizações...")
    sistema.plotar_funcoes_pertinencia()
    
    # Exemplo de uso interativo
    print("\n" + "=" * 60)
    print("EXEMPLO DE USO INTERATIVO")
    print("=" * 60)
    
    exemplos = [
        (5, 10),   # Tempo rápido, cordialidade máxima
        (25, 5),   # Tempo médio, cordialidade média
        (45, 2),   # Tempo lento, cordialidade baixa
        (15, 8)    # Tempo médio, cordialidade alta
    ]
    
    for tempo, cordialidade in exemplos:
        resultado = sistema.avaliar_atendimento(tempo, cordialidade)
        print(f"\nTempo: {tempo}min, Cordialidade: {cordialidade}/10 → Qualidade: {resultado['qualidade_final']:.2f}/10")

if __name__ == "__main__":
    main()